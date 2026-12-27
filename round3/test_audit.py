# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Tests dual gates round 3 V2. Classical toy only."""
import audit_v2

def test_scores():
    for base in (1330000, 1340000):
        c = audit_v2.claims(audit_v2.run_set(base))
        assert all(c.values()), [k for k, v in c.items() if not v]

def test_exact_zeros():
    m = audit_v2.run_set(1330000)
    for k in ("epoch_after_revoke", "guardian_alone", "deny_wins_active",
              "attacker_rebind", "post_grace_old"):
        assert m[k] == 0.0, k

def test_oracle_ordering():
    m = audit_v2.run_set(1340000)
    assert m["verbose"] > m["generic20"] > m["generic5"]

if __name__ == "__main__":
    test_scores(); test_exact_zeros(); test_oracle_ordering()
    print("3/3 OK")
