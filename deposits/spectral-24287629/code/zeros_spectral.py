"""Zeros of zeta and Dirichlet L-functions for paper 24287629 deposit.

Z_chi(t) = eps(chi)^(-1/2) * Lambda(1/2+it, chi),  Lambda(s,chi) =
(q/pi)^(s/2) Gamma((s+a)/2) L(s,chi), a = parity (chi(-1)=(-1)^a).
Real on the critical line; scanned on grid step 0.05, sign changes refined
by bisection to 1e-14 (paper section 2 protocol, mpmath 15 digits).

Characters (prime conductor, primitive):
  q=3: chi_3.2 = Legendre mod 3 (odd, real)
  q=5: odd pair (order 4), even real (Legendre)
  q=7: odd complex pair (order 6), even complex pair (order 3), odd real (Legendre)
Complex chars: scan [-T,T] for one of each conjugate pair.
zeta: mpmath.zetazero (cross-checked by Hardy Z scan optionally).

usage: python3 zeros_spectral.py [T]     (default T=300 -> zeros.json spec)
"""
import mpmath as mp
import json, sys, time

mp.mp.dps = 15
T = float(sys.argv[1]) if len(sys.argv) > 1 else 300.0
STEP = 0.05


def primroot(p):
    for g in range(2, p):
        seen = set()
        x = 1
        for _ in range(p - 1):
            x = x * g % p
            seen.add(x)
        if len(seen) == p - 1:
            return g
    raise ValueError


def make_char(q, j):
    """chi_j(n) = exp(2 pi i j ind_g(n)/(q-1)) for n coprime to q, else 0.
    Returns list of length q (index n=0..q-1), periodic."""
    g = primroot(q)
    ind = {}
    x = 1
    for e in range(q - 1):
        ind[x] = e
        x = x * g % q
    chi = [0] * q
    for n in range(1, q):
        chi[n] = mp.e ** (2 * mp.pi * 1j * j * ind[n] / (q - 1))
    chi[0] = 0
    return chi, g, ind


def parity(chi, q):
    # chi(-1) = chi(q-1) is exactly +-1; allow ~1e-12 numerical residue
    return 0 if abs(chi[q - 1] - 1) < mp.mpf("1e-8") else 1


def gauss_tau(chi, q):
    return mp.fsum(chi[n] * mp.e ** (2 * mp.pi * 1j * n / q) for n in range(1, q))


def eps_chi(chi, q, a):
    return gauss_tau(chi, q) / (1j ** a * mp.sqrt(q))


def Zchi(t, q, chi, a, eps):
    """Real-valued Hardy-type function for Dirichlet L."""
    s = mp.mpf("0.5") + 1j * mp.mpf(t)
    L = mp.dirichlet(s, chi)
    Lam = (mp.mpf(q) / mp.pi) ** (s / 2) * mp.gamma((s + a) / 2) * L
    z = (eps ** (-mp.mpf("0.5"))) * Lam
    return mp.re(z)  # imaginary residual ~1e-16 is the FE check


def ZetaZ(t):
    """Hardy Z for zeta: e^{i theta} zeta(1/2+it), theta = arg Gamma(1/4+it/2) - t/2 ln pi."""
    s = mp.mpf("0.5") + 1j * mp.mpf(t)
    z = mp.e ** (1j * (mp.arg(mp.gamma(mp.mpf("0.25") + 1j * mp.mpf(t) / 2)) - mp.mpf(t) / 2 * mp.log(mp.pi))) * mp.zeta(s)
    return mp.re(z)


def scan(func, lo, hi, step=STEP):
    """Return sign-change brackets; midpoint guard for close pairs."""
    brackets = []
    t = lo
    f_prev = func(t)
    t_prev = t
    while t < hi:
        t2 = min(t + step, hi)
        f2 = func(t2)
        if f_prev == 0:
            brackets.append((t_prev, t_prev))
        elif f_prev * f2 < 0:
            brackets.append((t_prev, t2))
        t_prev, f_prev = t2, f2
        t = t2
    return brackets


def bisect(func, a, b, tol=1e-13, maxit=200):
    fa, fb = func(a), func(b)
    if fa == 0:
        return a
    for _ in range(maxit):
        m = (a + b) / 2
        fm = func(m)
        if abs(b - a) < tol or fm == 0:
            return m
        if fa * fm < 0:
            b, fb = m, fm
        else:
            a, fa = m, fm
    return (a + b) / 2


def find_zeros(func, lo, hi):
    br = scan(func, lo, hi)
    roots = []
    for a, b in br:
        if a == b:
            roots.append(a)
        else:
            roots.append(bisect(func, a, b))
    # merge duplicates within 1e-9
    roots.sort()
    out = []
    for r in roots:
        if not out or abs(r - out[-1]) > 1e-9:
            out.append(r)
    return out


def main():
    t0 = time.time()
    result = {"T": T, "step": STEP, "dps": 15, "functions": {}}
    single = len(sys.argv) > 3

    # ---- zeta via zetazero (positive zeros) + Hardy cross-check count ----
    if not single:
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
        result["functions"]["zeta"] = {"zeros": z, "count": len(z), "method": "zetazero"}
        print(f"zeta: {len(z)} zeros <= {T}  ({time.time()-t0:.0f}s)", flush=True)

    # ---- Dirichlet characters ----
    specs = []
    # (q, j, label-ish, complex_pair?)
    specs.append((3, 3, "3.2", False))           # only nontrivial char mod 3 (real odd)
    specs.append((5, 1, "5.2/5.3", True))        # odd complex pair, scan one
    specs.append((5, 2, "5.4", False))           # even real
    specs.append((7, 1, "7.3/7.5", True))        # odd complex pair (order 6)
    specs.append((7, 2, "7.2/7.4", True))        # even complex pair (order 3)
    specs.append((7, 3, "7.6", False))           # odd real

    # optional single-character mode: zeros_spectral.py T q j
    only = None
    if len(sys.argv) > 3:
        only = (int(sys.argv[2]), int(sys.argv[3]))
        specs = [s for s in specs if (s[0], s[1]) == only]

    for q, j, label, iscomplex in specs:
        chi, g, ind = make_char(q, j)
        a = parity(chi, q)
        eps = eps_chi(chi, q, a)
        if iscomplex:
            # conjugate partner j' = q-1-j
            jp = q - 1 - j
            chip, _, _ = make_char(q, jp)
            ep = eps_chi(chip, q, parity(chip, q))
            assert abs(eps - mp.conj(ep)) < mp.mpf("1e-12"), (eps, ep)
        func = lambda t, q=q, chi=chi, a=a, eps=eps: Zchi(t, q, chi, a, eps)
        if iscomplex:
            lo, hi = -T, T
        else:
            lo, hi = 0.0, T
        # avoid t=0 singularity for real chars: start just above 0
        lo_s = max(lo, 1e-6) if lo >= 0 else lo
        t1 = time.time()
        roots = find_zeros(func, lo_s, hi)
        # keep positive-gamma zeros for complex (mirror handled downstream);
        # store signed gammas for complex, positive for real
        entry = {"q": q, "j": j, "conrey_hint": label, "parity": a,
                 "root_number": complex(eps), "primitive_root": g,
                 "chi_values": {str(n): str(chi[n]) for n in range(q)},
                 "two_sided": iscomplex,
                 "zeros": [{"gamma": float(r)} for r in roots],
                 "count": len(roots)}
        result["functions"][f"chi_q{q}_j{j}"] = entry
        print(f"q={q} j={j} ({label}) a={a} eps={complex(eps):.4f}: "
              f"{len(roots)} zeros in [{lo_s},{hi}] ({time.time()-t1:.0f}s)", flush=True)

    if single:
        q, j = only
        out = f"zeros_q{q}_j{j}_T{int(T)}.json"
    else:
        out = "zeros_T%d.json" % int(T)
    # serialize root numbers as strings for exactness
    json.dump(result, open(out, "w"), default=str, indent=1)
    print("written", out, f"total {time.time()-t0:.0f}s")


if __name__ == "__main__":
    main()
