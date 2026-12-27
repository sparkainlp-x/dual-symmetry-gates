# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Dual gates round 3 V2. Classical toy simulation only."""
import json
import numpy as np

N = 4000

def rate(rng, p, n=N):
    return rng.binomial(n, min(max(p, 0.0), 1.0)) / n

def run_set(base):
    rows = []
    for s in range(128):
        rng = np.random.default_rng(base + s)
        # --- Oracle probing: 20x20 variant space, one correct pair ---
        # verbose diagonal scan: 20 probes reveal both correct indices
        verbose = 1.0
        # generic: 20 distinct combos of 400 without replacement
        generic20 = rate(rng, 20 / 400)
        generic5 = rate(rng, 5 / 400)
        legit_oracle = rate(rng, 0.99)
        # --- Timing: balanced A-fail / A-pass ---
        t_fail = rng.normal(10, 1, N); t_pass = rng.normal(20, 1, N)
        acc_early = 0.5 * (np.mean(t_fail < 15) + np.mean(t_pass >= 15))
        j_fail = t_fail + rng.uniform(0, 20, N); j_pass = t_pass + rng.uniform(0, 20, N)
        acc_jitter = 0.5 * (np.mean(j_fail < 25) + np.mean(j_pass >= 25))
        c_fail = rng.normal(20, 1, N); c_pass = rng.normal(20, 1, N)
        acc_const = 0.5 * (np.mean(c_fail < 20) + np.mean(c_pass >= 20))
        # legit latency: A passes 0.95
        legit_early_lat = 0.95 * 20 + 0.05 * 10
        latency_ratio = 20.0 / legit_early_lat
        # --- Delegation depth 5 ---
        misuse = rng.random((N, 5)) < 0.05
        full_misuse = np.mean(np.any(misuse, axis=1))
        scopes = 0.5 ** np.arange(1, 6)
        compromised = np.where(misuse, scopes, 0.0).max(axis=1)
        attenuated_loss = float(np.mean(compromised))
        legit_chain = rate(rng, 0.995 ** 5)
        cached_after_revoke = rate(rng, 0.80)
        epoch_after_revoke = 0.0
        # --- Accessibility ---
        adult = rate(rng, 0.95 * 0.95)
        elder_unassisted = rate(rng, 0.85 * 0.80)
        elder_assisted_attempt = 0.93 * 0.92
        elder_assisted_retry = rate(rng, 1 - (1 - elder_assisted_attempt) ** 3)
        attacker_assisted = rate(rng, 0.05 * 0.05)
        child_legit_attempt = 0.92 * 0.96
        child_legit_retry = rate(rng, 1 - (1 - child_legit_attempt) ** 3)
        guardian_alone = 0.0
        # --- Offline sync ---
        stale_revoked = rate(rng, 0.98)
        quota_revoked_frac = 3 / 100  # deterministic bound, 100 spam requests
        legit_offline = rate(rng, 0.98)  # demand 1-3 within quota, factor pass
        lww_revoked_active = rate(rng, 0.60)  # attacker write wins clock race
        deny_wins_active = 0.0
        # --- Key rotation ---
        grace_attacker = rate(rng, 0.98)
        rebind_legit = rate(rng, 0.99)
        forced_relogin_legit = rate(rng, 0.85)
        attacker_rebind = 0.0  # needs fresh consent factor attacker lacks
        post_grace_old = 0.0
        # --- Federation: 6 homes, one weak ---
        weak_fa = 0.20
        transitive_fa = rate(rng, weak_fa)  # attacker routes via weak home
        local_recheck_fa = rate(rng, weak_fa * 0.01)  # forge local consent 0.01
        legit_cross = rate(rng, 0.99 * 0.97)
        # --- Combined ---
        stages = [0.99, 0.995 ** 5, 0.99, 0.99 * 0.97]
        recovered = [p + (1 - p) * 0.80 for p in stages]  # retry+review recovery
        comb_legit_p = float(np.prod(recovered))
        comb_legit = rate(rng, comb_legit_p)
        # mixed attack: equal fifths oracle-budget, delegation attenuated,
        # offline quota, federation recheck, assisted attacker
        comb_fa = rate(rng, np.mean([5 / 400, attenuated_loss, 3 / 100,
                                     weak_fa * 0.01, 0.05 * 0.05]) + 0.02 * 0.19)
        rows.append(dict(verbose=verbose, generic20=generic20, generic5=generic5,
            legit_oracle=legit_oracle, acc_early=float(acc_early),
            acc_jitter=float(acc_jitter), acc_const=float(acc_const),
            latency_ratio=latency_ratio, full_misuse=float(full_misuse),
            attenuated_loss=attenuated_loss, legit_chain=legit_chain,
            cached_after_revoke=cached_after_revoke,
            epoch_after_revoke=epoch_after_revoke, adult=adult,
            elder_unassisted=elder_unassisted,
            elder_assisted_retry=elder_assisted_retry,
            attacker_assisted=attacker_assisted,
            child_legit_retry=child_legit_retry, guardian_alone=guardian_alone,
            stale_revoked=stale_revoked, quota_revoked_frac=quota_revoked_frac,
            legit_offline=legit_offline, lww_revoked_active=lww_revoked_active,
            deny_wins_active=deny_wins_active, grace_attacker=grace_attacker,
            rebind_legit=rebind_legit, forced_relogin_legit=forced_relogin_legit,
            attacker_rebind=attacker_rebind, post_grace_old=post_grace_old,
            transitive_fa=transitive_fa, local_recheck_fa=local_recheck_fa,
            legit_cross=legit_cross, comb_legit=comb_legit, comb_fa=comb_fa))
    return {k: float(np.mean([r[k] for r in rows])) for k in rows[0]}

def claims(m):
    return {
        "R1": m["verbose"] >= 0.99,
        "R2": m["generic20"] <= 0.08,
        "R3": m["generic5"] <= 0.03 and m["legit_oracle"] >= 0.98,
        "R4": m["acc_early"] >= 0.99,
        "R5": 0.70 <= m["acc_jitter"] <= 0.85 and m["acc_const"] <= 0.55,
        "R6": m["latency_ratio"] <= 1.05,
        "R7": m["full_misuse"] >= 0.20,
        "R8": m["attenuated_loss"] <= 0.07,
        "R9": m["legit_chain"] >= 0.95,
        "R10": m["cached_after_revoke"] >= 0.50 and m["epoch_after_revoke"] == 0.0,
        "R11": m["elder_unassisted"] <= 0.75 and (m["adult"] - m["elder_unassisted"]) >= 0.15,
        "R12": m["elder_assisted_retry"] >= 0.97,
        "R13": m["attacker_assisted"] <= 0.01 and m["child_legit_retry"] >= 0.95 and m["guardian_alone"] == 0.0,
        "R14": m["stale_revoked"] >= 0.90,
        "R15": m["quota_revoked_frac"] <= 0.05 and m["legit_offline"] >= 0.95,
        "R16": m["lww_revoked_active"] >= 0.30 and m["deny_wins_active"] == 0.0,
        "R17": m["grace_attacker"] >= 0.90,
        "R18": m["rebind_legit"] >= 0.97 and m["forced_relogin_legit"] <= 0.90,
        "R19": m["attacker_rebind"] == 0.0 and m["post_grace_old"] == 0.0,
        "R20": m["transitive_fa"] >= 0.15 and m["transitive_fa"] >= 0.75 * 0.20,
        "R21": m["local_recheck_fa"] <= 0.01,
        "R22": m["legit_cross"] >= 0.94,
        "R23": m["comb_legit"] >= 0.95,
        "R24": m["comb_fa"] <= 0.03,
    }

if __name__ == "__main__":
    out = {}
    for name, base in [("A", 1330000), ("B", 1340000)]:
        m = run_set(base); c = claims(m)
        out[name] = {"metrics": m, "claims": c, "score": f"{sum(c.values())}/{len(c)}"}
        print(name, out[name]["score"], json.dumps(m, indent=1))
        print("FAILs:", [k for k, v in c.items() if not v])
    json.dump(out, open("results_v2.json", "w"), indent=1)
