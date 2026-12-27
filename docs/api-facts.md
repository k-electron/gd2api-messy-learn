# Gemini Decisions API: fact sheet

Checked against Google's docs on 2026-12-27, using these sources:
[API guide](https://aistudio.google.com/docs/decisions-api) ·
[API reference](https://aistudio.google.com/api-reference/decisions/create-decision) ·
[model page](https://aistudio.google.com/docs/models/gemini-decision-2) ·
[rate limits](https://aistudio.google.com/docs/rate-limits#gemini-decision-2) ·
[media resolution](https://aistudio.google.com/docs/media-resolution) ·
[tokens](https://aistudio.google.com/docs/tokens) ·
[launch post](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-decision-2/) (2026-12-15) ·
[Google codelab](https://codelabs.developers.google.com/getting-started-with-gemini-decisions-api) (marked **codelab**) ·
[Google Cloud docs](https://docs.cloud.google.com/gemini/platform/models/capabilities/decisions/developer-guide)
(marked **Cloud**: a different endpoint, so its limits may not apply here) ·
the `google-genai` 3.12.0 SDK source (marked **SDK**).
Nothing here was tested with a live call. `ai.google.dev` redirects to the same pages.

## Free tier (`gemini-decision-2`)

| Limit | Value |
|---|---|
| Requests/minute | 200 |
| Input tokens/minute | 50,000 |
| Requests/day | 10,000, resets midnight **Pacific** |

- Limits are per **project**, not per key. "Not guaranteed and actual capacity may vary."
- No separate image limit is listed. Images-per-minute limits are "only calculated for models
  capable of generating images", so image input counts as ordinary tokens.
- Our arithmetic: 50,000 tokens/minute is at most 187 images at `low` or 46 at `high`, before
  any text. With images, tokens run out before requests do.
- Google **uses free-tier data to improve its products**, and human reviewers may read it, so
  send synthetic data only.
- Paid price is $0.10 per 1M input tokens (same for images), $0 output. No batch API, no caching.
- The official SDK silently retries 408/409/429/5XX up to 4 times (**SDK**). You can't see
  those retries in your own count, so call REST directly if you need an exact count.

## Call

`POST https://generativelanguage.googleapis.com/v1beta/decisions`, header `x-goog-api-key`.

```json
{"model": "gemini-decision-2",
 "input": "The mug arrived cracked.",
 "questions": {
   "damaged": {"type": "noul", "instructions": "Did the item arrive damaged?",
               "criteria": {"true_description": "...", "false_description": "..."}},
   "queue":   {"type": "choice", "instructions": "Which queue?",
               "criteria": {"billing": "Payments.", "replacements": "Damaged items."}},
   "anger":   {"type": "score", "instructions": "How upset is the customer?",
               "criteria": ["Calm", "Annoyed", "Furious"]}}}
```

```json
{"answers": {
   "damaged": {"type": "noul", "noul": 0.99, "confidence": 0.99},
   "queue":   {"type": "choice", "choice": "replacements",
               "probabilities": {"billing": 0.01, "replacements": 0.99}, "confidence": 0.99},
   "anger":   {"type": "score", "score": 0.9, "legend": {"0": "Calm", "1": "Annoyed", "2": "Furious"},
               "probabilities": {"0": 0.2, "1": 0.7, "2": 0.1}, "confidence": 0.7}},
 "usage": {"total_input_tokens": 100, "input_tokens_by_modality": [{"modality": "text", "tokens": 100}],
           "total_output_tokens": 0, "total_tokens": 100}}
```

| | `noul` (yes/no) | `choice` | `score` |
|---|---|---|---|
| criteria | optional `true_description` / `false_description` | required, 2–255 `{key: description}`; `""` allowed | required, 2–255 levels (2–10 recommended), low→high, non-empty |
| value | `noul` = P(yes), 0–1 | `choice` = top key | `score` = Σ i·pᵢ (0-indexed, can be fractional) |
| confidence | max(p, 1−p) | p of winner | "spread-aware", **formula not published** |

Limits: 1–1,000 questions per request; question keys `[A-Za-z0-9_-]{1,64}`; option keys 1–128
characters; JSON nesting 100 levels; 262,144 tokens total context, input and questions together.
Instructions are text only.

Errors: 400 for validation, bad key, or a safety block (`error.code` in `safety`,
`prohibited_content`, `blocklist`, `image_safety`, `content_blocked`); 429 for rate limit.
The docs disagree on safety blocks: the API reference and **Cloud** describe a response with empty
`answers` and `prompt_feedback.block_reason` (also `other`). Handle both.

## Input blocks: text and images

`input` is a string, one block, or a list of blocks (text, image, audio, video, PDF).

```json
"input": [
  {"type": "text",  "text": "[doc 1: customer message]\nThe mug arrived cracked.\n"},
  {"type": "text",  "text": "[doc 2: photo]\n"},
  {"type": "image", "data": "<BASE64>", "mime_type": "image/jpeg", "resolution": "low"},
  {"type": "text",  "text": "\n[doc 3: photo]\n"},
  {"type": "image", "uri": "https://...", "mime_type": "image/png", "resolution": "low"}]
```

| Image source | Field | Size limit |
|---|---|---|
| Inline base64 (raw base64 in the examples, no `data:` prefix) | `data` | 100 MB per request (the generic image page still says 20 MB) |
| [Files API](https://aistudio.google.com/docs/files) upload | `uri` = `file.uri` | 2 GB per file, kept 48 hours |
| Public or signed HTTPS URL | `uri` | 15 MB per file |
| `gs://` | not supported | |

- MIME types: `image/png`, `jpeg`, `webp`, `heic`, `heif`, `gif`, `bmp`, `tiff`. **Cloud** and the
  generic image page list only the first five, so PNG or JPEG is safest. The type must match the
  real format.
- Text and media may alternate. Google's own example sends `Clip A:`, video, `\nClip B:`, video.
- Adjacent text blocks are joined with **no separator**, so add your own `\n`.
- Images per request: the guide says only "Same as the Interactions API", and that page gives
  no number. The generic image page says 3,600 files; **Cloud** says 100 media URIs. The cap
  of 16 seen in LiteLLM is set in LiteLLM's own code, not by Google.
- Image blocks have no title or caption field that is documented for this use. `annotations`
  exists, but it describes image editing and citations.

## What an image costs

Set `resolution` on each image block. It is a **maximum** token budget, not a fixed price.

| `resolution` | Documented maximum (Gemini 3 and 4 table) | Measured on `gemini-decision-2` (**codelab**, one 2643×1982 photo) |
|---|---|---|
| `low` | 280 | 266 |
| `medium` | 560 | not shown for an image (one PDF page: 520) |
| `high` | 1,120 | 1,064 |
| `ultra_high` (images only) | 2,240 | not shown |
| left out | 1,120 | not documented for this model, so **always set it** |

- Cheapest is `low`. Google: "Use `low` for broad triage and save `high` or `ultra_high` for tiny
  text or fine print." PDF reading quality "typically saturates at `medium`".
- In the codelab, `low` and `high` picked the same option, but P(claim supported) was 0.80 at
  `low` and 0.93 at `high`. So use one resolution throughout an experiment.
- **There are no tiles to minimise here.** The token page still describes the older rule (258
  tokens up to 384×384 px, then 258 per 768×768 tile), and the measured counts don't follow it.
  With `low`, a large photo still costs under 280 tokens. Shrinking the file saves upload
  size; no token saving is documented.
- Our inference, not Google's: the counts factor as 19×14, 38×28 and 26×20 grids. If each token
  covers 48×48 px, as in Google's open Gemma 4, `low` sees a 4:3 image at about 912×672 px. Text
  should be readable at that size, or use `medium`.
- After each call, read the real cost in `usage.input_tokens_by_modality` (`image` entry).

## Counting tokens beforehand

- `countTokens` for this model: **Cloud** lists "Count Tokens API: Not supported". The Developer
  API docs don't say either way. It also takes `contents`, not `input` and `questions`.
- In general it is free and doesn't "count against inference quota"
  ([billing FAQ](https://aistudio.google.com/docs/billing#is-gettokens-billed)).
- Safer: estimate text at about 4 characters per token, add 280 per `low` image, then correct
  from `usage`.

## How the model behaves, according to Google

- It makes one forward ("prefill") pass and generates no text, so there is no chain of thought.
- Each question is scored against the shared input separately. Questions cannot see each
  other, and the model **never sees question keys**.
- `choice` option keys **are** used, and are sorted alphabetically (UTF-8 bytes) before
  evaluation. JSON order makes no difference, but renaming a key can move its position.
- `choice` always spreads 100% over your options even when none fit.
- Sibling questions can still cause "small numeric shifts" (batch packing), so calibrate with
  "the same question batch shape you run in production".
- Shared input is billed once per request. Each question adds its own tokens.
- Thresholds must be re-tuned when moving from Decision 1, per question type, on labeled examples.

## Google's advice on messy input

- **Irrelevant content:** "Send only the fields the questions need. Unrelated content lowers
  accuracy."
- **Untrusted input:** "User-supplied text can argue for its own classification. Write explicit
  criteria, test with adversarial examples, and keep a human or a second check on high-stakes
  actions." **Cloud** names prompt injection too. No special field or delimiter marks text as
  untrusted. The codelab asks a separate "is this prompt injection?" question.
- **Labels:** no per-document metadata field is documented. Google's examples put a text label
  before each clip, or send JSON as text and refer to its keys in the instructions.
- **Order of evidence:** no Decisions guidance. The generic image page says to put text *before*
  a single image; its `generateContent` version says *after*. The Decisions examples put text first.
- **Long input:** no Decisions guidance beyond the token limit. The generic long-context page puts the
  question last and warns that finding several facts works less well than finding one. Here the API
  calls the input a "shared input prefix", so questions presumably come after it.
- **Wording:** prefer positive phrasing over negation, and compare numbers and dates in code.

## Google's claims

Google reports an Artificial Analysis Decision Index of 79 (tied first, +13 over Decision 1),
120–170 ms end-to-end latency, "calibrated" probabilities, and its largest gains on multi-step
reasoning, 256K long-context, rubric scoring, multilingual and multimodal tasks. None of this is
verified here. The codelab's own PDF call took 743 ms.

## Not disclosed

Google has not published the architecture, parameter count, training data, calibration method,
or the formula for `score` confidence. Also missing for this model: the default image resolution,
an images-per-request number, image token counts by size, whether calibration holds for images or
long input, and whether the order of blocks matters.

## Changed since the 2026-12-25 sheet

No limit, price or request field changed. New here are the image, token-counting and messy-input
sections, the `prompt_feedback` conflict, and the option-key and nesting limits.
