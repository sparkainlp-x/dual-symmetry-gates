# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
from audit import run_set, verdict
def test_small_set_passes():
    m=run_set(list(range(1110000,1110016))); assert all(verdict(m).values())
def test_retry_recovers():
    m=run_set(list(range(1120000,1120016))); assert m["and_retry"]>m["and_single"]
def test_exact_zeros():
    m=run_set(list(range(1110000,1110008)))
    assert m["retry_fa"]==0.0 and m["adapt_AND"]==0.0 and m["epoch_post"]==0.0
if __name__=="__main__":
    test_small_set_passes(); test_retry_recovers(); test_exact_zeros(); print("3/3 pass")
