<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->

# Dual Symmetry Gates Make-100 — Summary

Sparky checks two doors, then checks what happens when good people fumble the keys. 🦫💙

Classical toy simulation only. No physics or security-product claim. Zero external replication.

## Result

**V1: 13/13 + 13/13 both fresh disjoint seed sets** (128 seeds each, A 1110000s, B 1120000s), preregistration frozen + sha256 before code. Tests 3/3.

## Measured (Set A / Set B)

1. **Noisy legit price is real:** AND single-attempt legit acceptance **0.795 / 0.797** (residual noise + 10% consent dropout + 5% flaky proof). The clean toy hid this cost; here it is.
2. **Bounded retry pays it back:** retry ≤3 fresh attempts → **0.992 / 0.992**, while attack false-accept stays **exactly 0.0** — retry helps noise, not forgery, because legit failure is random and attack failure is structural.
3. **Revocation needs an epoch:** snapshot consent accepts post-revocation requests (1.0, hole measured); authority-epoch check rejects exactly 0.0 post-revocation, pre-revocation legit 1.0. Grace window completes in-flight legit without opening post-grace acceptance.
4. **Adaptive attacker:** learning/forging the cheaper factor defeats A-alone, B-alone, and OR (≥0.95); AND false-accept stays **0.0**. One perfect forgery is never enough.
5. **Disagreement arbitration:** noisy legit disagreement rate **0.190**. Fail-closed AND keeps false-accept 0.0. Review-queue arbitration (human checks both underlying factors) recovers legit ≥0.99 at false-accept 0.0 — price is queue load (~190 reviews/1000 noisy requests, exploratory). Metric-tiebreak arbitration admits metric-high attacks (>0.20): metrics must never arbitrate.
6. **Cost/latency:** cheap-first sequential AND (B lookup 1 unit, then A 10 units) expected legit cost **10.00** vs A-first **10.89**; parallel latency 10 < sequential 11; ordering security invariant false-accept 0.0 all orderings; attack cost amplification bounded (6.0 vs legit 10.0 units — short-circuit makes attacks cheaper to refuse than legit to accept).

## Exploratory sweeps (not claims, `sweep.py`)

- Retry frontier: dropout 0.30 needs retry 5 to reach 0.992; retry 3 reaches 0.946. Retry budget must scale with dropout.
- Harsher grace delay Exp(mean 3): grace 5 completes only 0.812 in-flight, grace 10 → 0.965. The preregistered U(0,5) delay was generous; real grace sizing is a measured tradeoff, not a constant.

## Laws

1. AND's legit price appears only under noise — and bounded retry refunds it without refunding attackers.
2. Revocation without epoch is a snapshot hole; epoch + grace separates in-flight legit from revoked future.
3. Adaptive learning collapses single gates and OR; AND requires compromising both factors.
4. Disagreement is information: review it with both factors, never break the tie with a metric.
5. Order gates cheap-first; security is ordering-invariant, cost is not.

## Honest limits

Several exact zeros are architectural by construction (epoch mismatch, one-factor forgery vs AND, structural attack retry) — they test policy composition, not real crypto/consent UX. Reviewer assumed perfect; reviewer error/capacity saturation not in preregistered claims. Toy parameters ours. Zero external replication.

Next falsifiable: imperfect reviewer + queue saturation, correlated noise (retry attempts not independent), both-factor partial compromise distributions overlapping legit, external replication withheld seeds.

Run: `python3 audit.py`, tests `python3 test_audit.py`, sweeps `python3 sweep.py` (numpy only).
