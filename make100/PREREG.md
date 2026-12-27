<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Preregistration V1 — Dual Symmetry Gates Make-100
Frozen before code. Classical toy only, no physics/security claim.
Seeds: Set A 1110000-1110127, Set B 1120000-1120127 (128/set, disjoint from V1/V2).
Per seed streams as in audit.py. Bars unmoved; FAILs kept.

Families: (1) noisy legit proof/consent + bounded retry, (2) partial/revoked
mid-stream + authority epoch, (3) adaptive attacker learning cheaper factor,
(4) gate-disagreement arbitration, (5) cost/latency ordering.

Claims (both sets must pass):
C1 Noisy legit (residual N(0.02,0.02) clipped>=0, consent dropout 0.10,
   proof flaky 0.05): AND single-attempt legit acceptance < 0.90 (price exists).
C2 AND + retry<=3 (fresh noise/nonce each attempt): legit >= 0.99.
C3 Retry does not help attacks: AND+retry false-accept == 0.0 exactly
   (forged residual 0.40 / no-consent categories, retry same category).
C4 Revocation mid-stream without epoch (snapshot consent): post-revocation
   acceptance > 0.50 (stale snapshot hole measured).
C5 With authority epoch check: post-revocation acceptance == 0.0 exactly,
   pre-revocation legit acceptance == 1.0.
C6 Grace window g=5 steps after revocation: in-flight legit completion
   >= 0.95 while post-grace revoked acceptance == 0.0.
C7 Adaptive attacker budget 200 probes learns cheaper factor: A-alone and
   B-alone eventual false-accept >= 0.95.
C8 Same adaptive attacker vs AND: false-accept == 0.0 (one factor forged
   perfectly is never enough); vs OR >= 0.95.
C9 Disagreement arbitration fail-closed (=AND): false-accept 0.0 and
   disagreement rate reported > 0 under noisy legit.
C10 Review-queue arbitration (human checks both factors, capacity>=queue):
   legit recovery >= 0.99 of noisy legit, false-accept == 0.0.
C11 Metric-tiebreak arbitration: false-accept > 0.20 (metric-high attacks
   win disagreements) — metrics must never arbitrate.
C12 Cost: sequential AND cheap-first (B then A) expected checks on legit
   < A-first; parallel latency == max(A,B) < sequential sum; ordering
   security invariant: false-accept identical 0.0 all orderings.
C13 Attack cost amplification bounded: short-circuit AND checks per attack
   <= checks per legit * 1.5 (attacker cannot force unbounded work).
