"""Regenerate q=7 gap-class elasticity predictions for paper 24287438.

Formula (7) of the paper:
  eps_s^(z) = rho'/(G_s*A) * sum_k (1-rho')^(k-2) (1-k rho') N_s^(z)(k)
  G_s(rho') = (1/A) sum_k rho'(1-rho')^(k-1) N_s^(z)(k)          [eq (5)]
  eps_s^Cr(p) = 1 - (k_s-1)p/(1-p) - q p (1-p)^(q-1)/(1-(1-p)^q)
  rho' = 2 q boost / ((q-1) ln x),  p = 2 q / ((q-1) ln x)

N_s^(z)(k): step-index-k pairs of admissible integers (c == a mod q, odd,
coprime to primes <= z other than 2,q) whose gap class is s = (gap/2q) mod q.
Computed by Nz_q7.py (adapted from deposit 23839724 mod3/z29.py).

Validation target: Table 5 of 24287438 (S29 column, 3 decimals).
"""
import json, numpy as np, time, hashlib, os

Q = 7
os.chdir(os.path.dirname(os.path.abspath(__file__)))

# windows: (label, lo, hi); blind = all except 1e13
WINDOWS = [("1e11", 1e11, 1e11 + 1e9), ("1e12", 1e12, 1e12 + 1e9),
           ("1e13", 1e13, 1e13 + 1e9), ("1e14", 1e14, 1e14 + 1e9),
           ("1e15", 1e15, 1e15 + 2e9)]
BLIND = ["1e11", "1e12", "1e14", "1e15"]

# Table 5 frozen values (S29 / Cramer), classes s=0..6 == gap residues 0,14,...,84 mod 98
T5_S29 = {
    "1e11": [-0.434, 0.068, 0.137, 0.246, -0.169, -0.061, -0.090],
    "1e12": [-0.399, 0.067, 0.123, 0.229, -0.157, -0.050, -0.073],
    "1e13": [-0.370, 0.067, 0.112, 0.214, -0.147, -0.041, -0.060],
    "1e14": [-0.344, 0.067, 0.102, 0.200, -0.137, -0.035, -0.050],
    "1e15": [-0.322, 0.067, 0.094, 0.188, -0.129, -0.029, -0.042]}
T5_CR = {
    "1e11": [-0.343, 0.265, 0.164, 0.063, -0.039, -0.140, -0.242],
    "1e12": [-0.309, 0.244, 0.152, 0.060, -0.032, -0.125, -0.217],
    "1e13": [-0.281, 0.226, 0.142, 0.057, -0.027, -0.112, -0.196],
    "1e14": [-0.257, 0.211, 0.133, 0.055, -0.023, -0.101, -0.179],
    "1e15": [-0.238, 0.197, 0.125, 0.052, -0.020, -0.093, -0.165]}


def load_N(z):
    d = json.load(open(f"N_q7_z{z}_a1.json"))
    return np.array(d["N"], float), d["A"], d["boost"]


def eps_sieve(N, A, boost, x):
    """eps_s^(z) at height x via eqs (5),(7). Returns (eps[7], G[7], rho')."""
    rp = 2 * Q * boost / ((Q - 1) * np.log(x))
    k = np.arange(1, N.shape[0], dtype=float)
    w = rp * (1 - rp) ** (k - 1)
    G = (w[:, None] * N[1:]).sum(0) / A
    w2 = (1 - rp) ** (k - 2) * (1 - k * rp)
    num = (w2[:, None] * N[1:]).sum(0)
    return rp * num / (G * A), G, rp


def eps_cramer(x):
    p = 2 * Q / ((Q - 1) * np.log(x))
    ks = np.array([Q if s == 0 else s for s in range(Q)], dtype=float)
    eps = (1 - (ks - 1) * p / (1 - p)
           - Q * p * (1 - p) ** (Q - 1) / (1 - (1 - p) ** Q))
    return eps, p


def main():
    models = {}
    for z in (23, 29):
        N, A, boost = load_N(z)
        models[z] = (N, A, boost)
        print(f"z={z}: A={A} boost={boost:.6f} N.shape={N.shape}")

    # evaluate at geometric center of each window; also test lo/hi/m3 conventions
    convs = {"geo": lambda lo, hi: np.sqrt(lo * hi),
             "lo": lambda lo, hi: lo,
             "m3": None}
    best = None
    for cname, xf in convs.items():
        if cname == "m3":
            continue
        maxd = 0.0
        for lab, lo, hi in WINDOWS:
            x = xf(lo, hi)
            e29, G, rp = eps_sieve(models[29][0], models[29][1], models[29][2], x)
            for s in range(7):
                maxd = max(maxd, abs(e29[s] - T5_S29[lab][s]))
        print(f"conv {cname}: max|eps_S29 - Table5| = {maxd:.5f}")
        if best is None or maxd < best[0]:
            best = (maxd, cname)

    # Cramer check at same convention
    cname = best[1]
    maxd_cr = 0.0
    for lab, lo, hi in WINDOWS:
        x = convs[cname](lo, hi)
        ec, p = eps_cramer(x)
        for s in range(7):
            maxd_cr = max(maxd_cr, abs(ec[s] - T5_CR[lab][s]))
    print(f"conv {cname}: max|eps_Cr - Table5| = {maxd_cr:.5f}")

    # canonical predictions: blind windows only, per model
    ts = time.strftime("%Y-%m-%d %H:%M:%S UTC", time.gmtime())
    for z in (23, 29):
        N, A, boost = models[z]
        entries = []
        for lab in BLIND:
            lo, hi = next((l, h) for n, l, h in WINDOWS if n == lab)
            x = convs[cname](lo, hi)
            e, G, rp = eps_sieve(N, A, boost, x)
            entries.append({"window": [lo, hi], "x_eval": x,
                            "rho_prime": rp, "eps": e.tolist()})
        doc = {"q": 7, "a": 1, "model": f"S{z}", "gap_class": "s = (gap/14) mod 7",
               "formula": "eqs (5),(7) of doi:10.5281/zenodo.24287438",
               "classes": "gap residues mod 98: 0,14,28,42,56,70,84",
               "windows": entries, "timestamp": ts}
        fn = f"prediction_q7_eps_S{z}.json"
        json.dump(doc, open(fn, "w"), indent=1)
        print(fn, hashlib.sha256(open(fn, "rb").read()).hexdigest())

    # all-heights validation file incl. 1e13 + cramer
    allh = []
    for lab, lo, hi in WINDOWS:
        x = convs[cname](lo, hi)
        row = {"window": [lo, hi], "x_eval": x}
        for z in (23, 29):
            N, A, boost = models[z]
            e, G, rp = eps_sieve(N, A, boost, x)
            row[f"eps_S{z}"] = e.tolist()
        ec, p = eps_cramer(x)
        row["eps_Cramer"] = ec.tolist()
        row["Table5_S29"] = T5_S29[lab]
        row["Table5_Cramer"] = T5_CR[lab]
        allh.append(row)
    json.dump({"q": 7, "a": 1, "windows": allh, "timestamp": ts},
              open("q7_eps_all_heights.json", "w"), indent=1)


if __name__ == "__main__":
    main()
