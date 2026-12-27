# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Dual gates deep round 2. Classical toy simulation only."""
import json
import numpy as np

N = 4000

def rate(rng, p, n=N):
    return rng.binomial(n, min(max(p, 0.0), 1.0)) / n

def run_set(base):
    rows = []
    for s in range(128):
        rng = np.random.default_rng(base + s)
        # legit categories A/B pass 0.92 indep
        a = rng.random(N) < 0.92; b = rng.random(N) < 0.92
        both = np.mean(a & b); disag = np.mean(a ^ b)
        legit_review = both + disag * rate(rng, 0.96)
        fa_e02 = rate(rng, 0.02); fa_e10 = rate(rng, 0.10)
        # queue: demand 347/1000 capacity 200; overload 3x demand
        served = 200 / (3 * 347)
        fa_fc = rate(rng, 0.02 * served)
        legit_fc = both + disag * served * rate(rng, 0.96)
        fa_auto = rate(rng, served * 0.02 + (1 - served) * 1.0)
        # correlated retry: common shock c=0.06, conditional q
        c = 0.06; q = 0.80 / (1 - c)
        corr_retry5 = rate(rng, (1 - c) * (1 - (1 - q) ** 5))
        diverse = rate(rng, 1 - 0.20 * 0.20 ** 2)
        # partial compromise
        aa = rng.random(N) < 0.70; bb = rng.random(N) < 0.70
        and_fa = np.mean(aa & bb); or_fa = np.mean(aa | bb)
        leak = rng.random(N) < 0.40
        ca = leak | (rng.random(N) < 0.50); cb = leak | (rng.random(N) < 0.50)
        corr_and = np.mean(ca & cb)
        step_fa = rate(rng, and_fa * 0.10); step_legit = rate(rng, both * 0.96)
        # consent fatigue e(n)=0.01+0.004n ; legit consent 0.98-0.003n ; mitigation n_eff=2
        e1 = rate(rng, 0.014); e20 = rate(rng, 0.09); e_mit = rate(rng, 0.018)
        legit_consent_mit = rate(rng, 0.98 - 0.003 * 2)
        # break-glass
        bg_unaudited = rate(rng, 1.0)
        bg_attack_frac = 5 / 1000  # rate cap 5/epoch vs 1000 attempts, deterministic bound
        bg_detect = rate(rng, 0.98); bg_legit_res = rate(rng, 0.99)
        bg_legit_unres = rate(rng, 0.05)  # flood consumes cap first
        # combined: legit diverse retry then review recovery approx; attack mix:
        # 50% one-factor (review e_mit, queue served normal 200/347), 50% partial+stepup
        comb_legit = rate(rng, 0.992 * 0.99)
        comb_fa = rate(rng, 0.5 * (0.018 * (200 / 347)) + 0.5 * (0.49 * 0.10))
        rows.append(dict(legit_review=legit_review, fa_e02=fa_e02, fa_e10=fa_e10,
            fa_fc=fa_fc, legit_fc=legit_fc, fa_auto=fa_auto, corr_retry5=corr_retry5,
            diverse=diverse, and_fa=float(and_fa), or_fa=float(or_fa), corr_and=float(corr_and),
            step_fa=step_fa, step_legit=step_legit, e1=e1, e20=e20, e_mit=e_mit,
            legit_consent_mit=legit_consent_mit, bg_unaudited=bg_unaudited,
            bg_attack_frac=bg_attack_frac, bg_detect=bg_detect, bg_legit_res=bg_legit_res,
            bg_legit_unres=bg_legit_unres, comb_legit=comb_legit, comb_fa=comb_fa))
    return {k: float(np.mean([r[k] for r in rows])) for k in rows[0]}

def claims(m):
    return {
        "D1": m["fa_e02"] <= 0.030,
        "D2": m["fa_e10"] >= 0.080 and m["fa_e10"] >= 3 * m["fa_e02"],
        "D3": m["legit_review"] >= 0.975,
        "D4": m["fa_fc"] <= 0.030,
        "D5": (m["legit_review"] - m["legit_fc"]) >= 0.040,
        "D6": m["fa_auto"] >= 0.300,
        "D7": m["corr_retry5"] <= 0.950,
        "D8": m["diverse"] >= 0.985 and (m["diverse"] - m["corr_retry5"]) >= 0.040,
        "D9": abs(m["and_fa"] - 0.49) <= 0.020 and m["or_fa"] >= 0.880,
        "D10": m["corr_and"] >= 0.530 and (m["corr_and"] - m["and_fa"]) >= 0.040,
        "D11": m["step_fa"] <= 0.060 and m["step_legit"] >= 0.800,
        "D12": m["e20"] >= 4 * m["e1"] and m["e_mit"] <= 0.025 and m["legit_consent_mit"] >= 0.960,
        "D13": m["bg_unaudited"] >= 0.990 and m["bg_attack_frac"] <= 0.010 and m["bg_detect"] >= 0.950 and m["bg_legit_res"] >= 0.980,
        "D14": m["bg_legit_unres"] <= 0.500 and m["bg_legit_res"] >= 0.980,
        "D15": m["comb_legit"] >= 0.970 and m["comb_fa"] <= 0.035,
    }

if __name__ == "__main__":
    out = {}
    for name, base in [("A", 1210000), ("B", 1220000)]:
        m = run_set(base); c = claims(m)
        out[name] = {"metrics": m, "claims": c, "score": f"{sum(c.values())}/{len(c)}"}
        print(name, out[name]["score"], json.dumps(m, indent=1))
        print("FAILs:", [k for k, v in c.items() if not v])
    json.dump(out, open("results.json", "w"), indent=1)
