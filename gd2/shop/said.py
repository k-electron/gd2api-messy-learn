"""Facts that customers told the shop in earlier conversations, found by rule and put into columns for the GBM.

Not written yet: this holds the interface, and no columns. `docs/said-brief.md` is the task of its author, who works from the store alone.
"""

from __future__ import annotations

import numpy as np
import pandas as pd

from .store import Store
from .table import Table


class Said:
    def __init__(self, store: Store, table: Table) -> None:
        self.store, self.table = store, table

    def columns(self, rows: np.ndarray) -> pd.DataFrame:
        """One row for each of `rows` (places in the table), in that order. Column names start with `said_`; values are numbers, NaN for unknown.
        A row uses only messages sent before `table.at[row]`, and no outcome of any order."""
        return pd.DataFrame(index=range(len(rows)))
