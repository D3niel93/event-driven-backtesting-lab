"""Mandatory integrity gate for raw tick data used by backtests."""

from pathlib import Path

import pandas as pd


class TickIntegrityError(RuntimeError):
    """Raised when tick data cannot be made safe for chronological analysis."""


def load_ticks_chronological(path: Path, columns=None) -> tuple[pd.DataFrame, dict]:
    """Load ticks, enforce chronology, and return an auditable integrity report."""
    requested = list(columns or ["ts", "price_ticks"])
    if "ts" not in requested:
        requested.insert(0, "ts")
    ticks = pd.read_parquet(path, columns=requested)
    if ticks.empty:
        raise TickIntegrityError(f"Empty tick file: {path}")
    if ticks.ts.isna().any():
        raise TickIntegrityError(f"Null timestamps in: {path}")

    originally_sorted = bool(ticks.ts.is_monotonic_increasing)
    original_index = ticks.index.to_numpy(copy=True)
    ticks = ticks.sort_values("ts", kind="mergesort")
    reordered_rows = int((ticks.index.to_numpy() != original_index).sum())
    ticks = ticks.reset_index(drop=True)

    if not ticks.ts.is_monotonic_increasing:
        raise TickIntegrityError(f"Timestamp order remains invalid after sorting: {path}")

    report = {
        "path": str(path),
        "rows": int(len(ticks)),
        "originally_sorted": originally_sorted,
        "reordered_rows": reordered_rows,
        "duplicate_timestamps": int(ticks.ts.duplicated().sum()),
        "first_timestamp": str(ticks.ts.iloc[0]),
        "last_timestamp": str(ticks.ts.iloc[-1]),
    }
    return ticks, report
