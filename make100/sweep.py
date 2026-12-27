# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Exploratory sweeps, not preregistered claims."""
import json, numpy as np
rng=np.random.default_rng(424242); n=200000
out={}
# retry x dropout
for drop in [0.0,0.05,0.10,0.20,0.30]:
    row={}
    for k in [1,2,3,5]:
        ok=np.zeros(n,bool)
        for _ in range(k):
            resid=np.clip(rng.normal(0.02,0.02,n),0,None)
            ok|=(rng.random(n)>=0.05)&(resid<=0.05)&(rng.random(n)>=drop)
        row[str(k)]=round(float(ok.mean()),4)
    out[f"dropout_{drop}"]=row
# grace window vs in-flight delay Exp(mean3)
delay=rng.exponential(3,n)
out["grace"]={str(g):round(float((delay<=g).mean()),4) for g in [1,3,5,10]}
# review queue load: disagreement rate x traffic
out["review_load_per_1000"]={str(d):round(1000*d*0.19,1) for d in [0.1,0.5,1.0]}
json.dump(out,open("sweep.json","w"),indent=1); print(json.dumps(out,indent=1))
