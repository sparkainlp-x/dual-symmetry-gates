# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
from audit import run_set, claims
def test_both_sets():
    for base in (1210000, 1220000):
        c = claims(run_set(base)); assert all(c.values()), c
def test_reviewer_monotonic():
    m = run_set(1210000); assert m["fa_e10"] > m["fa_e02"]
def test_queue_failclosed():
    m = run_set(1210000); assert m["fa_fc"] < m["fa_auto"]
if __name__ == "__main__":
    test_both_sets(); test_reviewer_monotonic(); test_queue_failclosed(); print("3/3 OK")
