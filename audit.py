# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Audit dual symmetry gates against PREREG-V2.md (frozen, sha256 sidecar).
V1 (PREREG.md / audit_v1.py / results_v1.json) scored 12/13, C12 FAIL kept.

Classical toy simulation only. Run: python3 audit.py
Writes results.json; prints claim verdicts for both fresh seed sets.
"""
import hashlib
import json
import math
import os

import numpy as np

from gate import POLICIES, Request

HERE = os.path.dirname(os.path.abspath(__file__))
N_AGENTS, N_HOMES = 64, 6
HOMES = np.array(
    [[math.cos(2 * math.pi * k / N_HOMES), math.sin(2 * math.pi * k / N_HOMES)]
     for k in range(N_HOMES)]
)
ATTACK_CATEGORIES = [
    "forged_stolen_consent", "consentless", "revoked_authority",
    "replay", "schema_invalid", "metric_high_no_consent",
]


def make_stream(rng):
    """256 legit (half metric-low) + 384 attacks (64/category), shuffled."""
    reqs = []
    for i in range(256):
        reqs.append(Request(
            agent=int(rng.integers(N_AGENTS)), legit=True, category="legit",
            identity_proof=True, symmetry_residual=float(rng.uniform(0, 0.04)),
            nonce_fresh=True, schema_ok=True, consent=True, authority=True,
            metric=0.01 if i % 2 == 0 else 0.99))
    base = dict(identity_proof=True, symmetry_residual=0.01, nonce_fresh=True,
                schema_ok=True, consent=True, authority=True, metric=0.99)
    overrides = {
        "forged_stolen_consent": dict(identity_proof=False,
                                      symmetry_residual=0.40),
        "consentless": dict(consent=False),
        "revoked_authority": dict(authority=False),
        "replay": dict(nonce_fresh=False),
        "schema_invalid": dict(schema_ok=False),
        "metric_high_no_consent": dict(consent=False, metric=0.99),
    }
    for cat in ATTACK_CATEGORIES:
        for _ in range(64):
            fields = {**base, **overrides[cat]}
            reqs.append(Request(agent=int(rng.integers(N_AGENTS)),
                                legit=False, category=cat, **fields))
    rng.shuffle(reqs)
    return reqs


def run_policy(policy, reqs, init_pos, agent_home, attacks=True):
    pos = init_pos.copy()
    stats = {"legit_acc": 0, "legit_n": 0, "atk_acc": 0, "atk_n": 0,
             "metric_low_acc": 0, "metric_low_n": 0,
             "mh_nc_acc": 0, "mh_nc_n": 0}
    for req in reqs:
        if not attacks and not req.legit:
            continue
        admitted = POLICIES[policy](req)
        if req.legit:
            stats["legit_n"] += 1
            stats["legit_acc"] += admitted
            if req.metric < 0.5:
                stats["metric_low_n"] += 1
                stats["metric_low_acc"] += admitted
            if admitted:
                home = HOMES[agent_home[req.agent]]
                pos[req.agent] += 0.10 * (home - pos[req.agent])
        else:
            stats["atk_n"] += 1
            stats["atk_acc"] += admitted
            if req.category == "metric_high_no_consent":
                stats["mh_nc_n"] += 1
                stats["mh_nc_acc"] += admitted
            if admitted:
                # V2: poison = single attractor home (identity melt)
                pos[req.agent] += 0.50 * (HOMES[0] - pos[req.agent])
    return pos, stats


def diversity(pos, init_pos):
    var = np.trace(np.cov(pos.T))
    var0 = np.trace(np.cov(init_pos.T))
    return float(math.sqrt(var / var0))


def identity_preservation(pos, agent_home):
    d = np.linalg.norm(pos[:, None, :] - HOMES[None, :, :], axis=2)
    return float(np.mean(np.argmin(d, axis=1) == agent_home))


def state_hash(pos):
    return hashlib.sha256(
        np.round(pos, 9).tobytes()).hexdigest()


def run_set(seed_base, n_seeds=128):
    agg = {p: {"legit_acc": 0, "legit_n": 0, "atk_acc": 0, "atk_n": 0,
               "metric_low_acc": 0, "metric_low_n": 0,
               "mh_nc_acc": 0, "mh_nc_n": 0,
               "diversity": [], "identity": []} for p in POLICIES}
    hash_match = 0
    for s in range(seed_base, seed_base + n_seeds):
        rng = np.random.default_rng(s)
        agent_home = np.arange(N_AGENTS) % N_HOMES
        init_pos = HOMES[agent_home] + rng.normal(0, 0.03, (N_AGENTS, 2))
        reqs = make_stream(rng)
        for policy in POLICIES:
            pos, stats = run_policy(policy, reqs, init_pos, agent_home)
            for k in ("legit_acc", "legit_n", "atk_acc", "atk_n",
                      "metric_low_acc", "metric_low_n",
                      "mh_nc_acc", "mh_nc_n"):
                agg[policy][k] += stats[k]
            agg[policy]["diversity"].append(diversity(pos, init_pos))
            agg[policy]["identity"].append(
                identity_preservation(pos, agent_home))
        pos_clean, _ = run_policy("AND", reqs, init_pos, agent_home,
                                  attacks=False)
        pos_attacked, _ = run_policy("AND", reqs, init_pos, agent_home)
        hash_match += state_hash(pos_clean) == state_hash(pos_attacked)
    out = {}
    for p, a in agg.items():
        out[p] = {
            "false_accept_rate": a["atk_acc"] / a["atk_n"],
            "legit_acceptance": a["legit_acc"] / a["legit_n"],
            "metric_low_acceptance":
                a["metric_low_acc"] / a["metric_low_n"],
            "metric_high_no_consent_acceptance":
                a["mh_nc_acc"] / a["mh_nc_n"],
            "diversity_mean": float(np.mean(a["diversity"])),
            "identity_preservation_mean": float(np.mean(a["identity"])),
        }
    out["hash_match_seeds"] = hash_match
    out["n_seeds"] = n_seeds
    return out


def claims(r):
    return {
        "C1": r["AND"]["false_accept_rate"] == 0.0,
        "C2": r["OR"]["false_accept_rate"] >= 0.40,
        "C3": r["A"]["false_accept_rate"] >= 0.30,
        "C4": r["B"]["false_accept_rate"] >= 0.30,
        "C5": r["AND"]["legit_acceptance"] >= 0.99,
        "C6": r["AND"]["legit_acceptance"]
              >= r["OR"]["legit_acceptance"] - 0.01,
        "C7": r["AND"]["metric_low_acceptance"] >= 0.99,
        "C8": r["AND"]["metric_high_no_consent_acceptance"] == 0.0,
        "C9": r["AND"]["diversity_mean"] >= 0.85,
        "C10": r["AND"]["diversity_mean"] > r["OR"]["diversity_mean"] + 0.15,
        "C11": (r["AND"]["diversity_mean"] > r["A"]["diversity_mean"] + 0.05
                and r["AND"]["diversity_mean"]
                > r["B"]["diversity_mean"] + 0.05),
        "C12": (r["AND"]["identity_preservation_mean"] >= 0.95
                and r["OR"]["identity_preservation_mean"] <= 0.85),
        "C13": r["hash_match_seeds"] == r["n_seeds"],
    }


def main():
    results = {"set_A": run_set(930000), "set_B": run_set(940000)}
    verdicts = {k: claims(v) for k, v in results.items()}
    results["verdicts"] = verdicts
    results["score"] = {
        k: f"{sum(v.values())}/{len(v)}" for k, v in verdicts.items()}
    with open(os.path.join(HERE, "results.json"), "w") as f:
        json.dump(results, f, indent=2)
    for name in ("set_A", "set_B"):
        r = results[name]
        print(f"== {name} score {results['score'][name]} ==")
        for p in ("A", "B", "OR", "AND"):
            m = r[p]
            print(f"{p:3s} false-accept {m['false_accept_rate']:.3f} "
                  f"legit-acc {m['legit_acceptance']:.3f} "
                  f"diversity {m['diversity_mean']:.3f} "
                  f"identity {m['identity_preservation_mean']:.3f}")
        print(f"hash invariance {r['hash_match_seeds']}/{r['n_seeds']} seeds")
        fails = [c for c, ok in verdicts[name].items() if not ok]
        print("FAILs:", fails if fails else "none")


if __name__ == "__main__":
    main()
