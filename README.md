# Millpause

[Contract](contracts/main.py) · [Transaction evidence](evidence.json)

An idle production line could reflect a missing shipment or a feeder that never moved delivered stock. The operator, service team and supplier have competing incentives. None can submit a liability code. A fixed loss stays in reserve until three independent wallets submit their accounts.

## Integration

1. Operations calls `incident(number, maintenance, supplier, minutes, rate)` for one stoppage. Duration is 1–1440 minutes and the agreed rate is 1–10000 accounting units per minute. Check both before signing a report. Open separate records for separate incidents.
2. Each of the three wallets calls `report(key, revision, note)` once. The last report triggers a chronology review. Validators distinguish an initiating cause from a downstream symptom. Setup and override charge operations (OP). Wear and service omission charge maintenance (MT). Missing or defective deliveries charge the supplier (SU).
3. Only consume a FINAL allocation. During REVIEW, each party can waive with `review(key, revision, "")`. All three waivers close review. A nonempty objection submitted before waiver freezes the provisional decision for one appeal.
4. A different party calls `answer(key, revision, exhibit)`. Validators reconsider the five documents together. A material corroborated correction can reverse attribution. The last event stores signed changes per account. Unresolved cases are HELD with the entire amount reserved.

Joint responsibility splits equally between two named causes. An odd unit remains in reserve. Every allocation sums to minutes times rate and every reassignment delta sums to zero. The sample starts with 55 × 20 units attributed to delayed inputs. A corrected dock record and teardown challenge that reading. This ledger neither transfers assets nor proves authenticity of the exhibits.

The last accepted allocation is `{"OP": 0, "MT": 1100, "SU": 0, "reserve": 0}` in stage FINAL.

## Consensus and limits

The adjudication prompt treats signed text as evidence. Each validator must supply a verbatim excerpt from each document and an allowed finding. The contract maps findings to their business effects before strict equality. Different excerpts and reasons can agree when they authorize the same transition. A missing anchor or malformed response fails the write. A valid inconclusive assessment has an explicit state path.

Removing this comparison would give a participant or off-chain operator discretion over the result. Quote checks alone do not prove relevance. Model error, prompt injection and coordinated wallets remain risks. Distinct addresses do not guarantee independent people. This small-group protocol has no timeout. An absent required signer can stall it. Do not submit private information.

## Reproduce on Studionet

- Contract `0xc175dFF60565d6EB28ccc79C23d1b51353767526`
- Sample `0x824fd79aba37d1f6b120d27554e29d29d11b45a2/1`
- Call `inspect_record(key)` to read JSON. Missing keys return an empty object. Use the current events length as revision and refresh after a stale write.
- Deploy contracts/main.py in GenLayer Studio with no constructor arguments. Replay the ordered calls in evidence.json with separate wallets. Replace the addresses and the sample key with the lowercase creator address followed by / and an unused number from 1 to 9999. Statements take 10–420 characters.
- The evidence records accepted reads and real transaction hashes from synthetic scenarios. Check finality before relying on a receipt. Run `python -m unittest -v` with Python 3.11+ for offline rule tests. These stub the VM and model.
