# Event-driven backtesting and validation

Research infrastructure for chronology, event ordering, fill assumptions and robust evaluation. This repository documents failures as well as fixes.

## Why chronology matters
The historical 15-minute rebuild audited 494 sessions / 9,344 bars. 491 source tick files were originally unsorted. Open/high/low matched reconstructed data, but **604 current closes and 608 next closes differed**. This is material for body, direction and next-bar features. The public audit summary is included; licensed raw ticks are not.

## Portable reference engine
`engine.py` implements stable ordering, timezone-aware timestamps, duplicate reporting, price-level take-profit fills, first-observed-tick stop fills and EOD liquidation. At equal timestamps original feed order is retained; this is not a claim that true exchange sequencing is recovered. A signal decision timestamp is mandatory: ticks at or before it cannot be used for execution.

Synthetic cases cover target-first, stop-first, timestamp ties, unsorted input and EOD. This educational engine is **not** the production order adapter and does not model queue position or broker routing.

## Reproduce
```bash
python -m unittest discover -s tests -v
```

## Validation status
See `docs/validation_protocol.md`. Passing the portable tests does not certify every historical strategy. Ten-day manual reconciliation, independent full-history replication, costs/fills, placebo/multiple-testing and temporal confidence intervals remain necessary where not evidenced.

The chronology audit and native replay evidence are partial checks, not a blanket “tick-by-tick verified” badge. Stored outputs remain provisional. `archive/tick_integrity.py` is the original parquet gate.

## Evidence, not performance promises
See [data provenance and limitations](docs/provenance.md). Results are backtests, not audited live returns. The public runnable commands reproduce derived-output analytics or synthetic checks, not the entire licensed-data research process.
