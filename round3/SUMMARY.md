<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Dual Gates Round 3 — Summary
Sparky checks what the two doors leak when attackers listen, delegate, go offline, and move between homes. 🦫💙
Classical toy simulation only. No physics or security-product claim. Zero external replication.
## Result
**V2 24/24 + 24/24 both fresh disjoint seed sets** (128 seeds/set, A 1330000s B 1340000s),
prereg frozen + sha256 before code each version. Tests 3/3.
V1 23/24 + 23/24, FAIL R23 kept: combined legit 0.927/0.927 < 0.95, frictions stacked
multiplicatively with no recovery. V2 single mechanism change (retry+review recovery
80% of legit stage failures, reviewer error 0.02 on disagreement share), bars unmoved.
## Measured V2 (A/B)
1. Oracle probing: verbose per-factor feedback attacker success 1.000 in 20 probes;
   generic AND-only 0.050; generic + budget 5: 0.013, legit 0.990. Feedback is a factor.
2. Timing: early-exit classifier accuracy 1.000; jitter-only 0.749; constant-time 0.500.
   Legit latency overhead constant-time 1.026x. Jitter hides half the leak, not all.
3. Delegation depth 5: full-scope any-delegate misuse 0.227/0.226; attenuated
   expected max compromised scope 0.047/0.047; legit chain 0.975. Cached full tokens
   after revocation 0.801; epoch-checked attenuated exactly 0.0.
4. Accessibility: elder unassisted legit 0.680 vs adult 0.903; assisted + retry<=3
   0.997/0.997; assisted attacker FA 0.0025; child assent+guardian 0.998;
   guardian-alone exactly 0.0. Assistance must raise legit, never lower the bar.
5. Offline sync: stale snapshot admits revoked 0.980; per-identity quota 3 caps
   revoked spam at 0.030 admitted fraction, legit offline 0.980. Last-writer-wins
   leaves revoked active 0.599/0.600; deny-wins epoch exactly 0.0.
6. Key rotation: grace window attacker (stolen old session) 0.980; seamless rebind
   legit 0.990 vs forced re-login 0.850; attacker rebind exactly 0.0 (fresh consent
   factor required); post-grace old session exactly 0.0.
7. Federation: transitive trust FA 0.200/0.199 = weakest home; destination
   local-consent re-check FA 0.002; legit cross-home 0.960.
8. Combined policy: legit 0.983/0.983, mixed-attack FA 0.022/0.022.
## Laws
Every side channel is a third gate in disguise: verbose feedback, early-exit timing,
cached delegation, stale offline state, grace windows, transitive trust each reopen
what AND closed. Fixes share one shape: generic answers, constant time, attenuated
expiring scope, deny-wins epochs, bounded quotas, fresh-consent rebind, local re-check.
Accessibility is a legit-friction problem, solved by assistance + retry, not by
weakening either factor. Combined frictions need a recovery path or legit pays product.
## Honest limits
Several exact zeros architectural by construction; rates (misuse, friction, reviewer,
clock race) are assumed inputs, not measured humans/systems; oracle space and quota
bounds are toy parameters; combined mix analytic. Zero external replication.
Next: measured timing distributions on real stacks, delegation misuse field data,
offline conflict traces, external replication.
Run: `python3 audit.py`, tests `python3 test_audit.py` (numpy only).
