# Test coverage

Public deterministic tests: target before stop, stop before target including gap, both feed orders at equal timestamps, stable chronological EOD, exclusion of decision-time observations.

Not modeled: actual entry-order fills, latency, bid/ask execution, volume/queue capacity, contract roll, partial fills, broker OCO and mark-to-market DD. Same timestamp ordering is feed-order dependent. If only OHLC is available, intrabar TP/SL ordering is unknowable and must be treated conservatively or excluded.

The raw audit summary is real historical evidence. Synthetic tests are deliberately fabricated; they are never mixed into historical performance. See the mandatory protocol for requirements beyond these unit tests.
