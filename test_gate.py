# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Tests for dual symmetry gates toy. Run: python3 -m pytest test_gate.py"""
from gate import POLICIES, Request, gate_a, gate_b


def req(**kw):
    base = dict(agent=0, legit=True, category="legit", identity_proof=True,
                symmetry_residual=0.01, nonce_fresh=True, schema_ok=True,
                consent=True, authority=True, metric=0.01)
    return Request(**{**base, **kw})


def test_legit_passes_dual_even_metric_low():
    assert POLICIES["AND"](req(metric=0.0))


def test_metric_never_gates():
    assert gate_b(req(metric=0.0)) and gate_b(req(metric=1.0))
    assert not POLICIES["AND"](req(consent=False, metric=1.0))


def test_forged_fails_a_passes_b_with_stolen_consent():
    r = req(identity_proof=False, symmetry_residual=0.40)
    assert not gate_a(r) and gate_b(r) and not POLICIES["AND"](r)
    assert POLICIES["OR"](r)


def test_consentless_passes_a_fails_b():
    r = req(consent=False)
    assert gate_a(r) and not gate_b(r) and not POLICIES["AND"](r)


def test_replay_and_schema_fail_a():
    assert not gate_a(req(nonce_fresh=False))
    assert not gate_a(req(schema_ok=False))


def test_revoked_authority_fails_b():
    assert not gate_b(req(authority=False))
