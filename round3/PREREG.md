<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Dual Gates Round 3 — Preregistration (frozen before code)
Classical toy simulation only. No physics or security-product claim. Zero external replication.
Seeds: set A base 1310000, set B base 1320000, 128 seeds/set, disjoint from prior rounds.
Gate: AND of identity (A) and consent (B); metrics never gate. Bars frozen below; FAILs kept.

## Families and claims (24)
Oracle probing (attacker searches 20x20 credential-variant space):
- R1 verbose per-factor feedback: attacker finds both factors within 20 diagonal probes >= 0.99.
- R2 generic AND-only feedback, 20 probes: success <= 0.08.
- R3 generic + probe budget 5: success <= 0.03 and legit success >= 0.98.
Timing side channel (early-exit vs constant-time, balanced classes):
- R4 early-exit timing classifier accuracy >= 0.99.
- R5 jitter-only (U0-20) accuracy in [0.70, 0.85]; constant-time accuracy <= 0.55.
- R6 constant-time legit latency overhead vs early-exit <= 1.05x.
Consent delegation chains (depth 5 delegates, misuse 0.05/holder):
- R7 full-scope re-delegation: any-delegate misuse >= 0.20.
- R8 attenuated scope (0.5^hop): expected max compromised scope fraction <= 0.07.
- R9 legit delegation chain completion >= 0.95.
- R10 after root revocation: cached full tokens accepted >= 0.50; epoch-checked attenuated accepted == 0.0 exactly.
Child/elder accessibility friction:
- R11 elder unassisted legit <= 0.75 and adult-elder gap >= 0.15.
- R12 elder assisted channel + retry<=3 legit >= 0.97.
- R13 assisted-channel attacker FA <= 0.01; child assent+guardian legit (retry<=3) >= 0.95; guardian-alone == 0.0 exactly.
Offline gate sync conflict:
- R14 stale-snapshot offline gate admits revoked >= 0.90.
- R15 per-identity offline quota 3: revoked spam admitted fraction <= 0.05; legit offline >= 0.95.
- R16 sync conflict: last-writer-wins revoked-active final >= 0.30; deny-wins (revocation epoch) == 0.0 exactly.
Key rotation mid-session (attacker holds stolen old session):
- R17 grace window accepting old session: attacker accepted >= 0.90.
- R18 seamless rebind legit >= 0.97; forced re-login legit <= 0.90.
- R19 attacker rebind (needs fresh consent factor) == 0.0 exactly; post-grace old session == 0.0 exactly.
Multi-home federation trust (6 homes, one weak FA 0.20, others 0.001):
- R20 transitive trust federation FA >= 0.15 (weakest link, >= 0.75x weak-home FA).
- R21 destination local-consent re-check FA <= 0.01.
- R22 legit cross-home with local re-check >= 0.94.
Combined:
- R23 combined policy (generic feedback+budget, constant-time, attenuated delegation, assisted+retry, offline quota+deny-wins, rebind, local re-check): legit >= 0.95.
- R24 combined mixed-attack FA <= 0.03.
