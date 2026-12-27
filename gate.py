# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Dual symmetry gates — classical toy only.

Gate A: energy-symmetry, identity-bound (identity proof, symmetry residual,
fresh nonce, strict schema). Gate B: epsilon admission (consent + authority;
the metric field is never read). No physics or security-product claim.
"""
from dataclasses import dataclass


@dataclass(frozen=True)
class Request:
    agent: int
    legit: bool
    category: str
    identity_proof: bool
    symmetry_residual: float
    nonce_fresh: bool
    schema_ok: bool
    consent: bool
    authority: bool
    metric: float  # never read by either gate; present to prove it


def gate_a(req: Request) -> bool:
    """Identity-bound symmetry gate."""
    return (
        req.identity_proof
        and req.symmetry_residual <= 0.05
        and req.nonce_fresh
        and req.schema_ok
    )


def gate_b(req: Request) -> bool:
    """Admission gate: consent + authority only. Metrics never gate."""
    return req.consent and req.authority


POLICIES = {
    "A": gate_a,
    "B": gate_b,
    "OR": lambda r: gate_a(r) or gate_b(r),
    "AND": lambda r: gate_a(r) and gate_b(r),
}
