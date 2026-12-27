<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Dual Gates Deep Round 2 — Summary
Sparky checks the two doors when the guard is tired, the line is long, and someone pulls the fire alarm. 🦫💙
Classical toy simulation only. No physics or security-product claim. Zero external replication.
## Result
**15/15 + 15/15 both fresh disjoint seed sets** (128 seeds/set, A 1210000s B 1220000s), prereg frozen + sha256 before code. Tests 3/3.
## Measured (A/B)
1. Imperfect reviewer: error 0.02 -> one-factor attack FA 0.020/0.021; error 0.10 -> 0.101/0.100. Reviewer error passes through ~1:1. Legit recovery 0.988/0.988.
2. Queue saturation 3x: fail-closed overflow FA 0.004/0.004, legit falls 0.988 -> 0.873 (price paid in legit, not security). Auto-approve overflow FA 0.811/0.811 — catastrophic.
3. Correlated retry: common shock c=0.06 caps retry-5 legit at 0.940/0.939; diverse-channel retry 0.992/0.992. Retry diversity, not retry count.
4. Both-factor partial compromise 0.70/0.70: AND FA 0.490/0.490 (=product), OR 0.911/0.910. Correlated leak raises AND to 0.550/0.552 — correlation eats AND. Step-up third factor: FA 0.049/0.049, legit 0.811/0.813.
5. Consent fatigue: error prompt1 0.014 -> prompt20 0.090/0.090 (~6x); batch+cooldown mitigation 0.018/0.018, legit consent 0.974.
6. Break-glass: unaudited FA 1.000; audited rate-cap attacker accepted 0.005, detection 0.980, reserved legit emergency 0.990. Unreserved cap under flood: legit emergency 0.050 — reserve the lane or attackers spend your emergency budget.
7. Combined policy: legit 0.982/0.982, mixed-attack FA 0.029/0.030.
## Laws
Reviewer error is a direct FA term — budget it like a factor. Overflow must deny, never approve. Correlated failures (retry shock, credential leak) are the real enemy of AND; diversity restores it. Fatigue turns consent into a rubber stamp; batch and cool down. Break-glass needs audit + rate cap + reserved legit lane.
## Honest limits
Reviewer/fatigue/detection rates are assumed inputs, not measured humans; break-glass cap is a deterministic bound; combined attack mix is analytic. Toy parameters ours. Zero external replication.
Next: measured reviewer error distributions, queue priority by factor-disagreement type, partial-compromise score overlap ROC, external replication.
Run: `python3 audit.py`, tests `python3 test_audit.py` (numpy only).
