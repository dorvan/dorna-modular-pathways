"""Merge per-character zeros JSONs + zeta file into zeros_T{T}.json.

usage: python3 merge_zeros.py T
Reads:  zeros_zeta_T{T}.json, zeros_q{q}_j{j}_T{T}.json (6 files)
Writes: zeros_T{T}.json  (same schema as zeros_spectral.py full run)
"""
import json, sys, glob, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from datapath import inp

T = int(float(sys.argv[1]))
funcs = {}

zf = inp(f"zeros_zeta_T{T}.json")
funcs["zeta"] = json.load(open(zf))["functions"]["zeta"]

need = [(3,3),(5,1),(5,2),(7,1),(7,2),(7,3)]
for q,j in need:
    f = inp(f"zeros_q{q}_j{j}_T{T}.json")
    entry = json.load(open(f))["functions"][f"chi_q{q}_j{j}"]
    funcs[f"chi_q{q}_j{j}"] = entry
    print(f"  q={q} j={j}: {entry['count']} zeros")

out = {"T": T, "step": 0.05, "dps": 15, "functions": funcs}
fn = f"zeros_T{T}.json"
json.dump(out, open(fn, "w"), default=str, indent=1)
total = sum(v.get("count",0) for v in funcs.values())
print(f"written {fn}: {len(funcs)} functions, {total} zeros total")
