# Millpause

[Studionet evidence](evidence.json) · [Contract](contracts/main.py)

Factory reporting systems often charge the same lost minute to two departments. This primitive accepts prose stoppage reports and recalculates chargeable loss without giving a central analyst authority to recode causes.

## Integration

Call `shift(number, duration)` for 1–1440 minutes. The opening wallet can add up to 32 reports via `log_stop(key, revision, a, b, note)`. Use half-open minute offsets [a,b) within the shift. Call `close_shift(key, revision)` to freeze totals.

Validators distinguish a scheduled exclusion, local failure, absent inputs and downstream congestion. The sweep partitions time at every endpoint. Planned time wins, followed by fault, starved and blocked. This is an explicit reporting convention. Contested minutes count segments covered by two or more reports once, even for identical causes.

Availability in basis points is floor(10000 × running / (duration − planned)), or null if fully excluded. In the sample 380 running minutes over 450 eligible minutes yield 8444. No notes implies assumed uptime. Consumers should check the seal and source records before using totals. This cannot detect omitted stops.

## Verify or replay

- Studionet contract `0xeC587c5011e78A0c09F33e30B64A1F999128c719`
- Record `0x81b5c10a6e2634fe454090da1b52a56e1b17deb6/1`
- Read `inspect_record(key)` for JSON. A missing record returns an empty object.
- Deploy the exact Python file in GenLayer Studio with no constructor arguments. Replay the methods and positional arguments in evidence.json using fresh wallets. Substitute the creator’s lowercase address followed by / and the chosen number (1–9999) for the key. Replace any nominated address with the second wallet. Revision equals the current length of events.
- Run `python -m unittest -v` with Python 3.11+ for offline rule tests. These stub the runtime. The evidence file contains real transaction hashes and successive accepted reads from synthetic inputs.

## Trust boundary

A validator checks that a quoted span occurs in the 10–420 character input and that each required field is in its closed vocabulary. Strict consensus compares the ordered semantic values, allowing different supporting spans. Unparseable answers fail the write. Without this step an operator could choose the classification that controls state. The excerpt check alone cannot prove reasoning quality. Model errors and prompt injection remain possible. Keep private information off chain.
