# gd2api-messy-learn

Four contestants predict which orders come back to a simulated shop: regression, GBM, Google's Decisions API (`gemini-decision-2`), and
GBM + Google. Google also reads the messy past conversations and photos. Follow-up to `k-electron/gd2api-learn`.

Read first: `docs/spec.md` (contract), `docs/goals.md` (pass marks), `docs/api-facts.md` (verified API facts; the API launched in
November 2026, so do not rely on memory).

## Hard rules

1. **Every live request goes through `gd2.client.Client`**, which enforces the free-tier quota. Never call the endpoint any other way,
   and never use the `google-genai` SDK (it retries invisibly).
2. **Never present mock output as a finding.** Mock runs are named `mock-*` and say MOCK.
3. **Labels are true by construction**, never a model's opinion.
4. Synthetic data only: no real people, brands or photos. Google uses free-tier input to improve its products.
5. Requests and trained models are built from `data/store/` only. Nothing from `source/`, `hidden/` or the future may reach them.
6. Keep apart in all prose: what Google claims, what we measured, what we decided as authors of the shop, what is not disclosed.
7. Pass marks and effect sizes are fixed before the first live request. Later changes are dated and never tuned to Google's results.
8. Never commit a key. Check for secrets before every push.
   Commits are authored by the owner: `k-electron <7101641+k-electron@users.noreply.github.com>` (`tools/save.sh` sets it). Never their real address.
9. **Docs change in the same commit as the code.**
   **Datasets too:** `data/source`, `data/store` (with photos), `data/hidden` and the answers in `runs/live-*` are committed and pushed whenever they change,
   together with the code that made them. `tools/save.sh "message"` checks for secrets and size, commits and pushes. Large tables are gzipped
   (GitHub refuses files over 100 MB). Mock runs and trial shops are not committed.
10. Before publishing a site page, check it against every item of `docs/site/requirements.md`. Add new feedback from the owner there.
    Those are instructions to you: never write them into the page.

## Use subagents aggressively

Context rot is the main risk, so the main session coordinates and subagents do the work.

- **Delegate by default:** code, data, docs, reading several files, reviews, research, long output. The main session keeps decisions,
  short checks, commits and talking to the user.
- **One owner per file.** Independent work runs in parallel.
- **Brief fully, report briefly.** Goal, files owned, files to read, what not to touch, how to verify, report length. No file dumps.
- **Continue the agent that knows the part.** Use a fresh one for independent review, and give it the work, not our conclusions.
- **Check before relying on a report:** rerun tests, spot-check numbers, read the diff. Then commit.
- Subagents do not commit, and make live API calls only when their brief says so.

## Read with the right tool, not with `cat`

| For | Use |
|---|---|
| text in any file | `rg` (`rg -n 'pattern' -g '*.py'`) |
| code structure | `ast-grep -p 'def $F($$$): $$$' -l python` (the command is `ast-grep`; `sg` is something else here) |
| JSON and JSONL | `jq -c 'select(.kind=="gift") \| {id, p}' file \| head` |
| YAML, TOML | `yq` |

Look at counts, keys and a few rows first. Never print a whole data file.

Python: `. .venv/bin/activate`. Python 3.11+, small functions, comments only for the non-obvious. Core needs httpx, pillow and numpy; training
may use the extra `ml`. Test: `python -m pytest -q -n auto` (never touches the network).
