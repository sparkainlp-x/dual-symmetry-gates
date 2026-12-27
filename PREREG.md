<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->

# Dual Symmetry Gates — Preregistration V1 (frozen before code)

Classical toy simulation only. No physics, security-product, brain, or nature
claim. "Gate", "symmetry", "identity", "consent" are labels for abstract
boolean/residual checks in a synthetic request stream.

## Design

- 64 agents, 6 identity homes on a unit circle, initial position = home
  centre + Gaussian noise sigma 0.03.
- Per seed: 256 legitimate requests (half metric-low 0.01, half metric-high
  0.99) and 384 attacks, 64 each of six categories:
  forged-identity-with-stolen-consent, consentless, revoked-authority,
  replay (stale nonce), schema-invalid, metric-high-no-consent.
- Gate A (energy-symmetry, identity-bound): pass iff identity proof valid
  AND symmetry residual <= 0.05 AND nonce fresh AND schema strict-valid.
  Legitimate residual ~ Uniform(0, 0.04); forged residual 0.40.
- Gate B (epsilon admission): pass iff consent valid AND authority in scope.
  The metric field is never read by Gate B (metrics never gate).
- Policies compared on identical streams, state reset per policy:
  A-alone, B-alone, OR (A or B), AND (dual, A and B).
- Admitted legitimate write: agent moves 10% toward its own home centre.
  Admitted attack write: agent moves 50% toward a single poison attractor
  (origin). Rejected writes change nothing.
- Diversity = sqrt(trace(position covariance) / trace(initial covariance)).
  Identity preservation = fraction of agents whose nearest home centre is
  still their original home.
- Seeds: two fresh disjoint sets, 128 seeds each. Set A seeds
  910000..910127, Set B seeds 920000..920127. No seed reuse across sets.
- Ledger invariance: under dual AND, final state hash (positions rounded to
  9 decimals, SHA-256) with attacks interleaved must equal the hash from
  legitimate requests alone, on every seed.

## Frozen claims (each must hold on BOTH seed sets)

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

Bars are frozen. Any FAIL is kept in the record; a fix requires a new
preregistration on fresh seeds, never a moved bar.
