"""Zeta zeros only (mpmath.zetazero enumeration), for spectral deposit.

usage: python3 zeta_only.py T   -> writes zeros_zeta_T{T}.json
Same schema fragment as zeros_spectral.py main() zeta block.
"""
import mpmath as mp
import json, sys, time

mp.mp.dps = 15
T = float(sys.argv[1])
t0 = time.time()
z = []
n = 1
while True:
    try:
        r = mp.zetazero(n)
    except Exception:
        break
    g = float(mp.im(r))
    if g > T:
        break
    z.append({"gamma": g, "n": n})
    n += 1
out = {"T": T, "step": 0.05, "dps": 15,
       "functions": {"zeta": {"zeros": z, "count": len(z),
                              "method": "zetazero"}}}
fn = f"zeros_zeta_T{int(T)}.json"
json.dump(out, open(fn, "w"), default=str, indent=1)
print(f"zeta: {len(z)} zeros <= {T}  ({time.time()-t0:.0f}s) -> {fn}", flush=True)
