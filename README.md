<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->

# Dual Symmetry Gates

Sparky checks two doors before anyone writes: is it really you, and did everyone agree? 🦫💙

Classical toy simulation only. No physics, security-product, brain, or nature claim. Zero external replication.

Gate A is identity-bound symmetry (identity proof, symmetry residual, fresh nonce, strict schema). Gate B is consent + authority; the metric field is never read. Policies compared on identical streams: A alone, B alone, OR, AND (dual).

**V2: 13/13 + 13/13** both fresh disjoint seed sets. AND false-accept 0.000, legit acceptance 1.000, diversity 0.999–1.000. A-alone and B-alone each false-accept 0.500. OR false-accept 1.000 — union of holes, not strengths. V1 12/13 FAIL kept in the record.

## Replicate it (one command)

```bash
git clone https://github.com/sparkainlp-x/dual-symmetry-gates && cd dual-symmetry-gates && python3 run_all.py
```

That runs all four audits on their frozen fresh seed sets plus every test file (numpy only, ~8 seconds), prints the verdict table, and exits nonzero on any mismatch. Expected: base **13/13 + 13/13**, make100 **13/13 + 13/13**, deep **15/15 + 15/15**, round3 **24/24 + 24/24**, all tests pass. Add `--verbose` for the full audit output. Each audit rewrites its own `results.json`, exactly as running it directly would. External replication is still zero — if your run disagrees, open an issue with your output; if it matches, you are the first clean run and we will name you.

Single waves: `python3 audit.py`, `python3 make100/audit.py`, `python3 deep/audit.py`, `python3 round3/audit.py` (run each from its own folder). Tests: `python3 test_gate.py` has no runner — use pytest where available, or just `run_all.py`.

See `SUMMARY.md` for laws, limits, and next falsifiable steps. Preregistrations frozen with sha256 before code each version.

## Play the game 🎮

Open [`game.html`](game.html) in a browser — no install. Test A alone, B alone, OR, and AND (dual) on the same wave of legit neighbours and attacks, then unlock the Make100 wave with retry and review-queue tools, and the Round3 side-channel wave (oracle probing, timing, delegation, accessibility, offline sync, federation — V2 24/24). Same measured laws as the audits: OR is the union of holes, AND false-accept 0.000, metrics never gate.
