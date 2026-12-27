<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->

# Dual Symmetry Gates — Preregistration V2 (frozen before V2 code)

Classical toy simulation only. No physics, security-product, brain, or nature
claim.

## Why V2 (V1 FAIL kept)

V1 scored 12/13 on both seed sets. C12 failed: with the poison attractor at
the origin, admitted attacks shrink agents toward the centre but preserve
their angular sector, so nearest-home identity preservation stayed 1.000
under every policy while diversity collapsed (OR 0.195). The V1 identity
metric could not see centre-collapse. V1 prereg, code, and results are kept
unchanged (PREREG.md, audit_v1.py, results_v1.json); no bar was moved.

## Single mechanism change

Admitted attack writes now move the agent 50% toward a single attractor
home centre (home 0) instead of the origin — identity melt into one home,
matching the earlier single-attractor law (diversity 0.0014 under one
attractor vs up to 0.995 under six homes). Everything else is identical to
V1: gates, categories, counts, thresholds, metrics, claim bars C1–C13
verbatim.

## Fresh seeds

Two fresh disjoint sets, 128 seeds each, disjoint from V1:
Set A seeds 930000..930127, Set B seeds 940000..940127.

## Frozen claims (identical bars to V1, both sets)

- C1  Dual AND false-accept rate on attacks == 0.0 exactly.
- C2  OR false-accept rate on attacks >= 0.40.
- C3  A-alone false-accept rate on attacks >= 0.30.
- C4  B-alone false-accept rate on attacks >= 0.30.
- C5  Dual AND legitimate acceptance >= 0.99.
- C6  Dual AND legitimate acceptance >= OR legitimate acceptance - 0.01.
- C7  Dual AND metric-low legitimate acceptance >= 0.99 (metrics never gate).
- C8  Dual AND metric-high-no-consent acceptance == 0.0 exactly.
- C9  Dual AND final diversity >= 0.85.
- C10 Dual AND diversity > OR diversity + 0.15.
- C11 Dual AND diversity > A-alone diversity + 0.05 AND
      > B-alone diversity + 0.05.
- C12 Dual AND identity preservation >= 0.95 AND OR identity
      preservation <= 0.85.
- C13 Dual AND ledger/state hash invariance under attacks: identical hash
      clean vs attacked on 128/128 seeds per set.
