"""Conversations as columns, for the GBM: what a competent team would take from the text without a language model.

For an order, the text is everything that was said in the customer's conversations before it, by both sides. From it come

- the usual summary: TF-IDF of single words and pairs, reduced by SVD;
- how well it matches the listing of the new order, as a whole and for the best matching conversation;
- telling terms: words that went with more (or fewer) returns than the tables explain, separately for each subcategory, category and
  common word of the listings, so that a word can count against one kind of product and nowhere else;
- a pairing of text and listing: a penalised logistic regression on all products of the two reduced forms.

The last two learn from outcomes. A row that is learned from gets its value from a copy that did not see that customer. No word or topic is
named here, and the words of the listings are chosen by frequency, not with the patterns of listing.py, whose author had seen the hidden list of
circumstances. The author of this file had, too, when choosing its parts (docs/models.md).

The facts that said.py finds by rule are added as they are.
"""

from __future__ import annotations

import re
from collections.abc import Sequence

import numpy as np
import pandas as pd

from . import listing
from .models import fit_logistic, sigmoid
from .store import Store
from .table import NEVER, Array, Log, Table, codes, happened_at

TOPICS = 40  # of the reduced text
PAIRED = 20  # of these, and of the listing's, that are multiplied with each other
TERMS = 8_000  # that may be telling
FOLDS = 5
TELLING = 2.5  # a term counts from this many standard errors on
PARTS = ("words", "said")
PENALTIES = (100.0, 1_000.0, 10_000.0)
FIRST_GUESS = ("product_logit", "excess", "customer_rate", "category_excess", "price", "size_never_kept", "discount_pct")  # what the tables explain, roughly
_QUOTED = re.compile(r"^\s*>.*$", re.M)
_CODES = re.compile(r"\b[A-Z]{3,4}-[A-Z]{3,4}-\S+|\b[a-z]?\d{4,}\b")


class Words:
    """The conversations of a store beside its table. What learns from no outcome is ready after __init__."""

    def __init__(self, store: Store, table: Table) -> None:
        from sklearn.decomposition import TruncatedSVD
        from sklearn.feature_extraction.text import CountVectorizer, TfidfTransformer
        from sklearn.preprocessing import normalize

        self.table = table
        numbers = {c: i for i, c in enumerate(dict.fromkeys(table.customers))}
        self.customer = np.array([numbers[c] for c in table.customers], dtype=np.int64)
        talks = [t for t in store.conversations.values() if t["customer_id"] in numbers]
        said = [(numbers[t["customer_id"]], i, m["at"], _clean(m["text"])) for i, t in enumerate(talks) for m in t["messages"]]
        who, talk = (np.array([m[k] for m in said], dtype=np.int64) for k in (0, 1))
        at = happened_at([m[2] for m in said])
        self.products = [store.products[s] for s in store.products]
        place = {s: i for i, s in enumerate(store.products)}
        self.product = np.array([place[s] for s in table.skus])
        self.listed = listing.terms(self.products)

        # Terms are chosen from what was said before the first test order.
        by_talk = pd.Series([m[3] for m in said])[at < table.cutoff].groupby(talk[at < table.cutoff]).agg(" ".join)
        counter = CountVectorizer(ngram_range=(1, 2), min_df=min(5, 1 + len(by_talk) // 200), max_df=0.4, max_features=40_000, token_pattern=r"(?u)\b[a-zA-Z0-9][\w']+\b", dtype=np.float32)
        seen = counter.fit_transform(by_talk)
        weigh = TfidfTransformer(sublinear_tf=True).fit(seen)
        messages = counter.transform([m[3] for m in said])

        # One document for each stretch of messages that some order had before it.
        log = Log(who, at).before(self.customer, table.at)
        states, self.document = np.unique(np.c_[log.low, log.high], axis=0, return_inverse=True)
        self.document = self.document.ravel()
        self.empty = states[:, 0] == states[:, 1]
        self.has_text = ~self.empty[self.document]
        counts = _added_up(messages[log.log.order], states)
        weights = weigh.transform(counts)
        shown = weigh.transform(counter.transform(map(_described, self.products)))
        size = min(TOPICS, seen.shape[0] - 1, seen.shape[1] - 1)
        svd = TruncatedSVD(size, random_state=1).fit(weigh.transform(seen))
        reduce = lambda m: np.pad(normalize(svd.transform(m)), ((0, 0), (0, TOPICS - size)))  # noqa: E731
        self.topics, self.shown = reduce(weights), reduce(shown)
        common = np.argsort(-np.asarray((seen > 0).sum(axis=0)).ravel(), kind="stable")[:TERMS]
        self.names = counter.get_feature_names_out()[common]
        self.present = (counts[:, common] > 0).astype(np.float32).tocsr()

        self.plain = {f"text_topic_{i + 1}": np.where(self.has_text, self.topics[self.document, i], np.nan) for i in range(TOPICS)}
        self.plain["text_terms"] = np.asarray((counts > 0).sum(axis=1)).ravel()[self.document]
        self.plain["text_like_listing"] = np.asarray(weights[self.document].multiply(shown[self.product]).sum(axis=1)).ravel()
        self.plain["text_like_listing_reduced"] = np.einsum("ij,ij->i", self.topics[self.document], self.shown[self.product])
        self.plain |= self._best_talk(messages, who, talk, at, len(talks), weigh, reduce)
        self.said = facts_said(store, table)

    def _best_talk(self, messages, who: Array, talk: Array, at: Array, talks: int, weigh, reduce) -> dict[str, Array]:  # noqa: ANN001
        """The match between the listing and the single conversation that fits it best, and the latest one."""
        from scipy.sparse import csr_matrix

        total = csr_matrix((np.ones(len(talk), np.float32), (talk, np.arange(len(talk)))), (talks, len(talk))) @ messages
        point = reduce(weigh.transform(total))
        # A conversation is used from its end on, so that no later message slips in.
        whose, ends = np.zeros(talks, np.int64), np.zeros(talks, np.int64)
        whose[talk] = who
        np.maximum.at(ends, talk, at)
        seen = Log(whose, np.minimum(ends, NEVER)).before(self.customer, self.table.at)
        rows, places = _spread(seen.low, seen.high)
        match = np.einsum("ij,ij->i", point[seen.log.order[places]], self.shown[self.product[rows]])
        best, last = np.full(len(self.product), np.nan), np.full(len(self.product), np.nan)
        starts = np.flatnonzero(np.r_[True, rows[1:] != rows[:-1]]) if len(rows) else np.zeros(0, int)
        if len(rows):
            best[rows[starts]] = np.maximum.reduceat(match, starts)
            last[rows] = match  # the latest one is written last
        return {"text_best_talk": best, "text_last_talk": last}

    def columns(self, rows: Array, returned: Array, asked: Array, parts: Sequence[str] = PARTS) -> pd.DataFrame:
        """The columns for `rows` (learned from) and then `asked` (not learned from). `parts` leaves some out, to see what they are worth."""
        both, n = np.r_[rows, asked], len(rows)
        said = self.said.iloc[both if "said" in parts else both[:0]].reset_index(drop=True)
        if "words" not in parts:
            return said if "said" in parts else pd.DataFrame(index=range(len(both)))
        fold = customer_folds(self.table.customers[rows], FOLDS)
        guess = self.table.frame.iloc[both][list(FIRST_GUESS)].to_numpy(float)
        guess = np.where(np.isnan(guess), np.nanmean(np.r_[guess[:n], np.zeros((1, guess.shape[1]))], axis=0), guess)
        known = fit_logistic(guess[:n], returned, 1.0)
        chance = known.predict(guess)
        out = {name: values[both] for name, values in self.plain.items()}
        out |= self._telling(rows, returned - chance[:n], chance[:n] * (1 - chance[:n]), fold, both)
        out["text_pairing"] = self._pairing(rows, returned, chance, fold, both)
        words = pd.DataFrame(out, dtype=np.float32)
        return pd.concat([words, said], axis=1) if "said" in parts else words

    def width(self, parts: Sequence[str] = PARTS) -> int:
        """How many columns `columns` gives."""
        return (len(self.plain) + 6 if "words" in parts else 0) + (self.said.shape[1] if "said" in parts else 0)

    def _groups(self, rows: Array) -> tuple[Array, list[slice]]:
        """For each row a 1 for its subcategory, its category and every common word in its listing."""
        category = codes([p["category"] for p in self.products])
        subcategory = codes(category, [p["subcategory"] for p in self.products])
        parts = [np.eye(subcategory.max() + 1)[subcategory], np.eye(category.max() + 1)[category], self.listed]
        ends = np.cumsum([0, *(p.shape[1] for p in parts)])
        return np.concatenate(parts, axis=1).astype(np.float32)[self.product[rows]], [slice(a, b) for a, b in zip(ends, ends[1:])]

    def _telling(self, rows: Array, surplus: Array, weight: Array, fold: Array, both: Array) -> dict[str, Array]:
        from scipy.sparse import csr_matrix

        groups, parts = self._groups(both)
        count, documents = len(rows), self.document[both]
        sums = []
        for k in range(FOLDS):
            mine = np.flatnonzero((fold == k) & self.has_text[rows])
            by_document = csr_matrix((np.ones(len(mine), np.float32), (documents[mine], np.arange(len(mine)))), (len(self.empty), len(mine)))
            sums.append([np.asarray(self.present.T @ (by_document @ (groups[mine] * w[mine, None]))) for w in (surplus.astype(np.float32), weight.astype(np.float32))])
        total = [sum(s[i] for s in sums) for i in (0, 1)]
        scores = np.zeros((len(both), len(parts), 3))
        whose = np.r_[fold, np.full(len(both) - count, FOLDS)]
        for k in range(FOLDS + 1):
            extra, known = (t - sums[k][i] if k < FOLDS else t for i, t in enumerate(total))
            effect = np.where(np.abs(extra) > TELLING * np.sqrt(np.maximum(known, 1e-9)), extra / (known + 1), 0)
            by_document = np.asarray(self.present @ effect.astype(np.float32))
            for here in _chunks(np.flatnonzero(whose == k)):
                points = by_document[documents[here]] * groups[here]
                for i, part in enumerate(parts):
                    scores[here, i] = np.c_[points[:, part].sum(axis=1), points[:, part].max(axis=1), points[:, part].min(axis=1)]
        out = {f"text_telling_{name}": scores[:, i, 0] for i, name in enumerate(("subcategory", "category", "listing"))}
        return out | {"text_telling_listing_max": scores[:, 2, 1], "text_telling_listing_min": scores[:, 2, 2]}

    def _pairing(self, rows: Array, returned: Array, chance: Array, fold: Array, both: Array) -> Array:
        """One Newton step from the first guess, with the penalty that does best on customers left out."""
        n, width = len(rows), PAIRED * PAIRED + PAIRED
        said, shown = self.topics[self.document[both]][:, :PAIRED], self.shown[self.product[both]][:, :PAIRED]
        has = self.has_text[both]
        sums = [(np.zeros((width, width)), np.zeros(width)) for _ in range(FOLDS)]
        make = lambda i: np.concatenate([(said[i, :, None] * shown[i, None, :]).reshape(len(i), -1), said[i]], axis=1) * PAIRED  # noqa: E731
        for k in range(FOLDS):
            for part in _chunks(np.flatnonzero((fold == k) & has[:n])):
                z, p = make(part), chance[part]
                sums[k][0].__iadd__((z.T * (p * (1 - p))) @ z)
                sums[k][1].__iadd__(z.T @ (returned[part] - p))
        whole = [sum(s[i] for s in sums) for i in (0, 1)]
        offset, best = np.log(chance / (1 - chance)), None
        for penalty in PENALTIES:
            weights = [np.linalg.solve(whole[0] - s[0] + penalty * np.eye(width), whole[1] - s[1]) for s in sums]
            weights.append(np.linalg.solve(whole[0] + penalty * np.eye(width), whole[1]))
            values, whose = np.zeros(len(both)), np.r_[fold, np.full(len(both) - n, FOLDS)]
            for k, w in enumerate(weights):
                for part in _chunks(np.flatnonzero((whose == k) & has)):
                    values[part] = make(part) @ w
            p = sigmoid(offset[:n] + values[:n])
            loss = -np.log(np.where(returned, p, 1 - p)).mean()
            if best is None or loss < best[0]:
                best = loss, values
        return best[1]

    def terms(self, rows: Array, returned: Array, group: int, most: int = 10) -> list[str]:
        """The terms that went with the most surplus returns in one subcategory. To look at, not used by any model."""
        chance = np.full(len(rows), returned.mean())
        mine = np.flatnonzero((self._groups(rows)[0][:, group] > 0) & self.has_text[rows])
        inside = self.present[self.document[rows[mine]]]
        extra = np.asarray(inside.T @ (returned - chance)[mine]).ravel() / np.sqrt(np.asarray(inside.T @ (chance * (1 - chance))[mine]).ravel() + 1)
        return [str(self.names[i]) for i in np.argsort(-extra)[:most]]


def facts_said(store: Store, table: Table) -> pd.DataFrame:
    """The columns of said.py for every row of the table. None if there is no such file."""
    try:
        from .said import Said
    except ModuleNotFoundError as e:
        if e.name != f"{__package__}.said":
            raise
        return pd.DataFrame(index=range(len(table.keys)))
    found = Said(store, table).columns(np.arange(len(table.keys)))
    if len(found) != len(table.keys):
        raise ValueError(f"said.py gave {len(found)} rows for {len(table.keys)} orders")
    if strangers := [c for c in found if not str(c).startswith("said_")] + [c for c in found if found.columns.tolist().count(c) > 1]:
        raise ValueError(f"said.py: columns must be called said_... and only once, not {strangers[0]!r}")
    found = found.reset_index(drop=True).astype(np.float32)
    if np.isinf(found.to_numpy()).any():
        raise ValueError("said.py: a value is infinite")
    return found


def customer_folds(customers: Sequence[str] | Array, folds: int, seed: int = 1) -> Array:
    """A fold for each row; all rows of a customer share one."""
    names, whose = np.unique(np.asarray(customers), return_inverse=True)
    return (np.random.default_rng(seed).permutation(len(names)) % folds)[whose.ravel()]


def _clean(text: str) -> str:
    """Without what the other side is quoted with, and without order numbers and SKUs."""
    return _CODES.sub(" ", _QUOTED.sub(" ", text)).lower()


def _described(product) -> str:  # noqa: ANN001
    return f"{product['subcategory']} {listing.words(product)}".lower()


def _added_up(messages, states: Array):  # noqa: ANN001, ANN202
    """The sum of rows low to high of `messages` for each (low, high)."""
    from scipy.sparse import csr_matrix

    document, message = _spread(states[:, 0], states[:, 1])
    return (csr_matrix((np.ones(len(message), np.float32), (document, message)), (len(states), messages.shape[0])) @ messages).tocsr()


def _spread(low: Array, high: Array) -> tuple[Array, Array]:
    """(i, j) for every j from low[i] up to high[i], in order."""
    many = high - low
    first = np.repeat(low - np.r_[0, np.cumsum(many)[:-1]], many)
    return np.repeat(np.arange(len(low)), many), np.arange(many.sum()) + first


def _chunks(rows: Array, size: int = 20_000) -> list[Array]:
    return [rows[i : i + size] for i in range(0, len(rows), size)]
