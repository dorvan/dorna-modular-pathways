"""N_s^(z)(k) for q=7, class a=1 (adapted from deposit 23839724 mod3/z29.py).

Admissible integers: c = 1 + 14*i (odd, ==1 mod 7), coprime to every prime
p <= z with p not in {2,7}.  For each sieving prime p, i is excluded when
1 + 14*i == 0 mod p.  Gap class of a step = (gap/14) mod 7  (<=> gap mod 98
in {0,14,...,84}).

usage: python3 Nz_q7.py <z> <K> <a>   (a in 1..6; a=1 -> c=1+14i,
       even a -> c=a+7 mod 14 handled via base residue)
"""
import numpy as np, json, time, sys

z = int(sys.argv[1]); K = int(sys.argv[2]); a = int(sys.argv[3]) if len(sys.argv) > 3 else 1
# sieving primes: p <= z, p not in {2, q=7}
qs = [p for p in range(3, z + 1) if all(p % d for d in range(2, int(p ** .5) + 1)) and p != 7]
Qs = int(np.prod(qs))
# base admissible class mod 14: odd and == a (mod 7)
# c = a + 7*k odd  <=>  k odd when a even, k even when a odd
# residues mod 14 that are odd and ==a mod7:
base = [r for r in range(14) if r % 2 == 1 and r % 7 == a % 7]
assert len(base) == 1, base
M = 14
c0 = base[0]
inv = {p: pow(M, -1, p) for p in qs}
N = np.zeros((K + 1, 7), np.int64); A = 0; S = 4 * 10 ** 7; EX = 4000; t0 = time.time()
for i0 in range(0, Qs, S):
    i1 = min(i0 + S, Qs)
    i = np.arange(i0, i1 + EX, dtype=np.int64)
    ok = np.ones(i.size, bool)
    for p in qs:
        r = (-(c0) * inv[p]) % p      # c0 + M*i == 0 mod p  <=>  i == r mod p
        ok[(r - i0) % p::p] = False
    idx = i[ok]
    nmain = int(np.searchsorted(idx, i1))
    A += nmain
    c = c0 + M * idx
    for k in range(1, K + 1):
        g = c[k:k + nmain] - c[:nmain]
        N[k] += np.bincount((g % 98) // 14, minlength=7)
    print(f'{i1 / Qs:.0%}', round(time.time() - t0), 's', flush=True, end=' | ')
boost = float(np.prod([p / (p - 1) for p in qs]))
out = f'N_q7_z{z}_a{a}.json'
json.dump({'z': z, 'q': 7, 'a': a, 'A': A, 'boost': boost, 'N': N.tolist()}, open(out, 'w'))
print('\nA=', A, 'Qs=', Qs, '->', out)
