#!/usr/bin/env python3
"""Generate S29 model parameters for the spectral deposit.

For each q in {3,5,7}: load the z=29 admissible-pair tables N_s(k),
evaluate the sieve-model shares p_s(u)=G_s and elasticities eps_s(u)
(predict_q7.py eqs. 5,7; rho'(u)=2q/((q-1)u)*boost), plus Cramer-in-class,
on a u-grid; average over each run's u-range with matched-filter weight du/u.

Outputs s29_params.json: per q -> per run (A,B) -> eps_s29[s], p_s29[s],
eps_cramer[s], plus u-grid curves for provenance.
"""
import json, numpy as np, os

HERE = os.path.dirname(os.path.abspath(__file__))
# S29 admissible-pair tables N_s(k): shipped in the deposit as
# data/N_z29_q{q}_a1.json (sources: deposits 23839724 mod3/mod5 and
# 24287438 q7).  Tries deposit layout (../data) then working-tree layout.
_NAMES = {3: "N_z29_q3_a1.json", 5: "N_z29_q5_a1.json",
          7: "N_z29_q7_a1.json"}
_CAND = [os.path.join(HERE, "..", "data"),
         os.path.join(HERE, "..", "deposit_spectral_companion", "data"),
         os.path.join(HERE, "data")]
_ALT = {3: "/tmp/gaps-mod-2q2-code/mod3/N_z29.json",
        5: "/tmp/gaps-mod-2q2-code/mod5/N/N_q5_z29_a1.json",
        7: "/Storage01/transfer/CONFLUENZA-Z9-ZENODO-UPLOAD_da_chatgpt_addon/work_newcalcs/deposit_q7_companion/data/N_q7_z29_a1.json"}
SRC = {}
for _q, _n in _NAMES.items():
    for _d in _CAND:
        _p = os.path.join(_d, _n)
        if os.path.exists(_p):
            SRC[_q] = _p
            break
    else:
        SRC[_q] = _ALT[_q] if os.path.exists(_ALT[_q]) else _p
QOF = {3: 3, 5: 5, 7: 7}
RUNS = {"A": (13.815510557964274, 23.025850929940457),
        "B": (18.420680743952367, 25.328436022934504)}

def loadN(q):
    d = json.load(open(SRC[q]))
    return np.array(d["N"], float), float(d["A"]), float(d["boost"])

def eps_sieve(N, A, boost, q, u):
    """u = log x. Returns (eps[nc], G[nc]=p_s, rho')."""
    rp = min(1.0, 2*q*boost/((q-1)*u))
    k = np.arange(1, N.shape[0], dtype=float)
    w = rp*(1-rp)**(k-1)
    G = (w[:, None]*N[1:]).sum(0)/A
    w2 = (1-rp)**(k-2)*(1-k*rp)
    num = (w2[:, None]*N[1:]).sum(0)
    return rp*num/(G*A), G, rp

def eps_cramer(q, u):
    p = 2*q/((q-1)*u)
    ks = np.array([q if s == 0 else s for s in range(q)], float)
    return (1-(ks-1)*p/(1-p) - q*p*(1-p)**(q-1)/(1-(1-p)**q)), p

def main():
    ugrid = np.arange(13.0, 26.5, 0.02)
    out = {"model": "S29", "note": "eps_s,p_s averaged over run u-range, weight du/u",
           "runs": {r: {"u": list(v)} for r, v in RUNS.items()}, "q": {}}
    for q in (3, 5, 7):
        N, A, boost = loadN(q)
        nc = N.shape[1]
        curves = {"u": ugrid.tolist(), "eps": [], "p": [], "cramer": []}
        for u in ugrid:
            e, G, _ = eps_sieve(N, A, boost, q, u)
            ec, _ = eps_cramer(q, u)
            curves["eps"].append(e.tolist()); curves["p"].append(G.tolist())
            curves["cramer"].append(ec.tolist())
        curves["eps"] = np.array(curves["eps"]); curves["p"] = np.array(curves["p"])
        curves["cramer"] = np.array(curves["cramer"])
        per_run = {}
        for r, (u1, u2) in RUNS.items():
            m = (ugrid >= u1) & (ugrid <= u2)
            w = 1.0/ugrid[m]; w /= w.sum()
            per_run[r] = {
                "eps_s29": (curves["eps"][m]*w[:, None]).sum(0).tolist(),
                "p_s29": (curves["p"][m]*w[:, None]).sum(0).tolist(),
                "eps_cramer": (curves["cramer"][m]*w[:, None]).sum(0).tolist(),
            }
        out["q"][str(q)] = {"n_classes": int(nc), "runs": per_run,
                            "curve": {k: (v.tolist() if hasattr(v, "tolist") else v)
                                      for k, v in curves.items()}}
        print(f"q={q}: nc={nc}  runA eps={np.round(per_run['A']['eps_s29'],4)}")
    json.dump(out, open("s29_params.json", "w"), indent=1)
    print("wrote s29_params.json")

if __name__ == "__main__":
    main()
