<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->

# Dual Symmetry Gates — Summary

Sparky checks two doors before anyone writes: is it really you, and did
everyone agree? 🦫💙

Classical toy simulation only. No physics, security-product, brain, or
nature claim. Local only, nothing pushed. Zero external replication.

## Result

- **V2: 13/13 + 13/13 (100% both fresh disjoint seed sets, 128 seeds each,
  Set A 930000–930127, Set B 940000–940127).** Tests 6/6.
- **V1: 12/13 + 12/13, FAIL kept** (seeds 910000s/920000s). C12 failed:
  poison-to-origin shrinks agents toward the centre but preserves angular
  sector, so nearest-home identity stayed 1.000 under OR while diversity
  collapsed to 0.195. The identity metric was blind to centre-collapse.
  V2 changed one mechanism — poison = single attractor home (identity
  melt) — under a new frozen preregistration on fresh seeds, same bars.

## Measured (V2, Set A / Set B)

| Policy | False-accept attacks | Legit acceptance | Diversity | Identity preserved |
|---|---|---|---|---|
| A alone (identity-bound symmetry) | 0.500 / 0.500 | 1.000 | 0.460 / 0.454 | 0.301 / 0.298 |
| B alone (consent + authority) | 0.500 / 0.500 | 1.000 | 0.453 / 0.455 | 0.296 / 0.299 |
| OR (either door) | 1.000 / 1.000 | 1.000 | 0.227 / 0.233 | 0.184 / 0.184 |
| **AND (dual)** | **0.000 / 0.000** | **1.000** | **0.999 / 1.000** | **1.000 / 1.000** |

- Metric-low legit acceptance under dual: 1.000. Metric-high-no-consent
  acceptance under dual: 0.000 exactly. The metric field is never read.
- Ledger/state hash invariance: clean vs attack-interleaved final state
  SHA-256 identical on 128/128 seeds per set under dual AND.
- Attack stream per seed: 384 attacks, 64 each of forged-identity-with-
  stolen-consent, consentless, revoked-authority, replay (stale nonce),
  schema-invalid, metric-high-no-consent; 256 legit requests.

## Laws

1. **Each single gate admits exactly the attacks the other was built to
   stop.** A-alone admits consentless/revoked/metric-high (0.500);
   B-alone admits forged/replay/schema (0.500). Neither door is a gate
   alone; each is half a gate.
2. **OR is worse than either single gate** (false-accept 1.000, diversity
   0.227, identity 0.184). "Either check passed" admits every attack that
   passes any one check — union of holes, not union of strengths.
3. **AND costs nothing on legit traffic in this toy** (acceptance 1.000,
   same as OR) because legit requests satisfy identity and consent by
   construction. The price of AND would appear only where legit identity
   proof or consent is noisy — not modelled here, stated plainly.
4. **Metrics never gate, in either direction:** metric-low legit passes
   (1.000), metric-high without consent is refused (0.000). Authority and
   consent decide; the score is decoration.
5. **Diversity/identity preservation is a downstream readout of admission
   policy:** dual keeps diversity 0.999–1.000 and identity 1.000; every
   weaker policy melts toward the single attractor (identity 0.18–0.30).
   Who gets admitted decides whether six homes survive.
6. **Rejected attacks leave no trace in state:** hash invariance 128/128
   per set — the dual gate's state after an attacked stream is bit-identical
   to the clean stream.

## Honest limits

- Toy parameters are ours: residual threshold 0.05, legit residual
  Uniform(0, 0.04), forged residual 0.40, write strengths 0.10/0.50,
  6 homes, 64 agents. Attack categories are cleanly separable by
  construction; no adaptive attacker, no noisy legit proof/consent, no
  key compromise of both factors at once.
- Boolean gate fields abstract away real cryptography, consent UX, and
  authority delegation. This tests policy composition (AND vs OR vs
  single), not any real security mechanism.
- Zero external replication.

## Next falsifiable

- Noisy legit identity proof / consent dropout: measure the legit-
  acceptance price of AND vs single gates (the cost this toy hides).
- Adaptive attacker who learns which factor is checked and forges the
  cheaper one; dual with unequal factor costs.
- Partial compromise: stolen consent + replayed-but-fresh-looking nonce
  distributions overlapping legit residuals.
- External replication on withheld seeds.

## Files

- `PREREG.md` + `.sha256` (V1 frozen), `PREREG-V2.md` + `.sha256` (V2 frozen)
- `gate.py` (Gate A / Gate B / policies), `audit.py` (= `audit_v2.py`),
  `audit_v1.py` (V1 record), `test_gate.py` (6 tests)
- `results.json` / `results_v2.json`, `results_v1.json` (FAIL kept)

Run: `python3 audit.py` (numpy only). Tests: `python3 -m pytest
test_gate.py` where pytest exists; verified here via direct test-function
runner, 6/6 pass.
