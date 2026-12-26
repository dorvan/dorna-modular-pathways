#!/usr/bin/env python3
"""Spectral analysis per paper 24287629 section 4.

Loads sieve_spectral outputs (spec_<tag>_W.bin / _aux.bin), builds per-(q,a)
gap-class series W_s(u), removes the smooth class-share component
p_hat_s(u) (cubic fit in 1/u over 0.1-blocks), tapers, FFTs, and runs the
band regression (eq.7) -> eps_hat_s(B) per band, compared with S29/Cramer.

Usage: spectral.py RUNSPEC [RUNSPEC...]   e.g. spectral.py runA runB0 runB1 ...
RUNSPEC = comma list of tags merged (runB = runB0,runB1,runB2,runB3)
"""
import numpy as np, json, struct, sys, os, math

DU = 2e-5
QS = [3, 5, 7]
NCLS = {3: 3, 5: 5, 7: 7}
NUNIT = {3: 2, 5: 4, 7: 6}
WBASE = {3: 0, 5: 6, 7: 26}
ABASE = {3: 0, 5: 2, 7: 6}
BANDS = [(10,50),(50,100),(100,200),(200,300),(300,600),(600,1000),(1000,2000),(2000,3000)]
PRIMARY = (10,300)   # gamma <= 300 validation band

def load(tag):
    """returns dict with nbins,u1,u2,W[(qi,a,s)] arrays, aux per (qi,a)."""
    d = f"spec_{tag}_dims.txt"
    hdr = open(d).read().split()
    nb = int(hdr[1]); u1 = float(hdr[3]); u2 = float(hdr[5])
    wb = open(f"spec_{tag}_W.bin","rb").read()
    nbw = struct.unpack('<q', wb[:8])[0]
    assert nbw == nb
    W = np.frombuffer(wb, '<f8', -1, 8)
    ab = open(f"spec_{tag}_aux.bin","rb").read()
    nba = struct.unpack('<q', ab[:8])[0]
    assert nba == nb
    naux = 12*nb
    off = 8
    Wtot = np.frombuffer(ab,'<f8',naux,off).reshape(12,nb); off += naux*8
    NOISE = np.frombuffer(ab,'<f8',naux,off).reshape(12,nb); off += naux*8
    CNT = np.frombuffer(ab,'<i8',naux,off).reshape(12,nb); off += naux*8
    PP = np.frombuffer(ab,'<f8',nb,off); off += nb*8
    CNTOT = np.frombuffer(ab,'<i8',nb,off)
    return dict(nb=nb,u1=u1,u2=u2,W=W,Wtot=Wtot,NOISE=NOISE,CNT=CNT,PP=PP,CNTOT=CNTOT)

def merge(tags):
    """merge same-range chunks: assumes identical nb,u1,u2."""
    ds = [load(t) for t in tags]
    nb,u1,u2 = ds[0]['nb'],ds[0]['u1'],ds[0]['u2']
    for d in ds[1:]:
        assert (d['nb'],d['u1'],d['u2'])==(nb,u1,u2), "range mismatch"
    W = sum(d['W'] for d in ds)
    Wtot = sum(d['Wtot'] for d in ds)
    NOISE = sum(d['NOISE'] for d in ds)
    CNT = sum(d['CNT'] for d in ds)
    PP = sum(d['PP'] for d in ds)
    CNTOT = sum(d['CNTOT'] for d in ds)
    # gap-class edge: first prime per (q,a) per chunk uncredited -> W sum
    # slightly < Wtot; acceptable (documented in README)
    return dict(nb=nb,u1=u1,u2=u2,W=W,Wtot=Wtot,NOISE=NOISE,CNT=CNT,PP=PP,CNTOT=CNTOT)

def series(d, qi, a, s):
    """W_s(u) for q=QS[qi], unit-index a (0-based), class s."""
    q = QS[qi]
    idx = (WBASE[q] + a*NCLS[q] + s)*d['nb']
    return d['W'][idx:idx+d['nb']]

def wtot(d, qi, a):
    q = QS[qi]
    idx = (ABASE[q]+a)*d['nb']
    return d['Wtot'][idx:idx+d['nb']]

def class_series(d, qi, a):
    """returns (S x nb) array of W_s for all s, plus W=sum_s."""
    q = QS[qi]; nc = NCLS[q]
    S = np.stack([series(d,qi,a,s) for s in range(nc)])
    return S, S.sum(0)

def taper(n, kind):
    """taper w(u) on n bins; normalized so sum(w*du)=Delta_u (paper du param
    is the effective width; we use standard windows and record kind)."""
    if kind == 'hann':
        w = np.hanning(n)
    elif kind == 'bh':  # four-term Blackman-Harris
        w = (0.35875 - 0.48829*np.cos(2*np.pi*np.arange(n)/(n-1))
             + 0.14128*np.cos(4*np.pi*np.arange(n)/(n-1))
             - 0.01168*np.cos(6*np.pi*np.arange(n)/(n-1)))
    else:
        raise ValueError(kind)
    return w

def spectrum(x, w, pad=4):
    """FFT of tapered series, zero-padded x`pad`. Returns freqs omega>=0
    (angular freq in units where bin spacing du -> dω = 2π/(n*du*pad)? ).
    We use np.fft.rfft on w*x padded to n*pad; frequency axis in cycles/u;
    paper omega is angular -> omega = 2π * fftfreq."""
    n = len(x)
    N = n*pad
    X = np.fft.rfft(w*x, N)
    freqs = np.fft.rfftfreq(N, d=DU)      # cycles per unit u
    omega = 2*np.pi*freqs                  # angular frequency
    return omega, X

def main():
    args = sys.argv[1:]
    # group tags: 'runA' -> [runA]; 'runB0,runB1,...' -> list
    groups = []
    for a in args:
        groups.append(a.split(','))
    for tags in groups:
        d = merge(tags)
        tag = '+'.join(tags)
        nb,u1,u2 = d['nb'],d['u1'],d['u2']
        u = u1 + (np.arange(nb)+0.5)*DU
        taper_kind = 'hann' if 'runA' in tags[0] else 'bh'
        w = taper(nb, taper_kind)
        out = {'run': tag, 'u_range':[u1,u2], 'nbins':nb, 'taper':taper_kind,
               'series':{}}
        for qi,q in enumerate(QS):
            for a in range(NUNIT[q]):
                S,Wu = class_series(d,qi,a)
                # smooth share p_s(u)=W_s/Wu; cubic-in-1/u fit per 0.1-block
                nc = S.shape[0]
                R = np.empty_like(S)
                # block index per bin
                blk = ((u - u.min())//0.1).astype(int)
                xinv = 1.0/u   # cubic fit in 1/u per paper
                for b in np.unique(blk):
                    m = blk==b
                    for s in range(nc):
                        ps = S[s,m]/np.maximum(Wu[m],1e-300)
                        # cubic fit ps ~ poly(1/u,3) weighted by Wu? unweighted
                        coef = np.polyfit(xinv[m], ps, 3)
                        ph = np.polyval(coef, xinv[m])
                        R[s,m] = S[s,m] - ph*Wu[m]
                # spectra: class spectrum T_ba (tapered W minus main term)
                # and per-class residual spectra Tt_s (tapered r_s).
                # Convention: spectrum() = sum_n w_n x_n e^{-i om n du}
                # (no du factor, no e^{-i om u1} phase -- consistent across
                #  Ta, Tt, Tm so it cancels in the regression).
                om, Ta_raw = spectrum(Wu, w)
                # main term: E[W_n] per bin = e^{u/2}*du  ->  M(om)=
                # (1/phi) int e^{u/2} w e^{-iomu} du = DU/phi * spectrum(e^{u/2},w)
                _, Tm_full = spectrum(np.exp(0.5*u), w)
                Ta = Ta_raw - Tm_full*DU/(q-1)
                Tt = [spectrum(R[s], w)[1] for s in range(nc)]
                # p_bar_s: measured mean class share over the run
                pbar = S.sum(1)/max(S.sum(),1e-300)
                out['series'][f'q{q}_a{a+1}'] = {
                    'bands': band_table(om, Ta, Tt, nc, pbar),
                    'counts': int(d['CNT'][ABASE[q]+a].sum()),
                    'p_bar': pbar.tolist(),
                }
        json.dump(out, open(f'spectral_{tag}.json','w'), indent=1)
        print(f"wrote spectral_{tag}.json")

def band_table(om, Ta, Tt, nc, pbar=None):
    """eq.7 regression per band: b_s = sum Re[Tt_s conj(Ta)] / sum |Ta|^2.
    eps_hat_s = b_s / p_bar_s. Returns per-band dict."""
    res = []
    Ta2 = np.abs(Ta)**2
    for lo,hi in BANDS:
        m = (om>=lo)&(om<hi)
        if m.sum()<10: continue
        den = Ta2[m].sum()
        bs = []
        for s in range(nc):
            num = (np.real(Tt[s][m]*np.conj(Ta[m]))).sum()
            bs.append(float(num/den) if den>0 else 0.0)
        row = {'band':[lo,hi],'n':int(m.sum()),'b_s':bs}
        if pbar is not None:
            row['eps_hat'] = [bs[s]/pbar[s] if pbar[s]>0 else None for s in range(nc)]
        res.append(row)
    return res

if __name__ == '__main__':
    main()
