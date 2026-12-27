<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Dual Gates Deep Round 2 — Preregistration (frozen before code)
Classical toy only. Fresh disjoint seeds: A 1210000s, B 1220000s, 128 seeds/set, n=4000 draws/seed/quantity.
Legit factor pass 0.92 each independent unless stated. Reviewer legit-approve 0.96.
Claims (both sets must pass):
D1 Imperfect reviewer: one-factor attack false-accept at reviewer error 0.02 is <=0.030.
D2 Reviewer error scales: FA at error 0.10 is >=0.080 and >=3x FA at 0.02.
D3 Review recovers legit: AND+review legit acceptance >=0.975.
D4 Queue saturation fail-closed: 3x review overload, overflow denied, attack FA <=0.030.
D5 Saturation costs legit: fail-closed overload legit acceptance drops >=0.040 vs unsaturated review.
D6 Auto-approve overflow is catastrophic: attack FA >=0.300 under same overload.
D7 Correlated retry ceiling: common-shock (c=0.06) retry-5 legit <=0.950.
D8 Diverse retry recovers: 1 primary + 2 diverse-channel retries legit >=0.985, gap vs correlated >=0.040.
D9 Partial both-factor compromise: attacker factor pass 0.70/0.70, AND FA within 0.020 of product 0.49, OR FA >=0.880.
D10 Correlated compromise eats AND: common leak raises AND FA >=0.530, >=0.040 above independent AND.
D11 Step-up third factor: applied to AND-pass, attacker FA <=0.060, legit >=0.800.
D12 Consent fatigue: consent error at prompt 20 >=4x prompt 1; batch+cooldown mitigation error <=0.025 and legit consent >=0.960.
D13 Break-glass: unaudited FA >=0.990; audited rate-limited attacker accepted fraction <=0.010, per-abuse detection >=0.950, reserved-lane legit emergency >=0.980.
D14 Break-glass flood: unreserved cap under attacker flood legit emergency <=0.500, reserved >=0.980.
D15 Combined policy (diverse retry + mitigated review + fail-closed queue + step-up): legit >=0.970, mixed-attack FA <=0.035.
