"""Exploratory extension, only Python 3 + NumPy. No upstream data required."""
from math import gcd,isqrt,comb,prod
from itertools import combinations
import numpy as np
import csv
def mean(lo,hi,r,n,factors):
    # All sites exceed the largest sieving factor.
    L=6*prod(factors)
    A=[x for x in range(lo+1,lo+L+1) if x%3==r and gcd(x,L//3)==1]
    d=len(A)
    M=sum((hi-x)//L+1 for x in A if x<=hi)
    assert 2<=n<=M
    w=n*(n-1)/M/(M-1)
    E=np.zeros(3)
    for k in range(1,M-n+2):
        cycles,tail=divmod(M-k,d)
        for j,x in enumerate(A):
            b,u=divmod(j+k,d)
            g=(b*L+A[u]-x)%18
            assert g in (0,6,12)
            E[g//6]+=w*(cycles+(j<tail))
        if k==M-n+1:break
        w*=(M-k-n+1)/(M-k-1)
        if w*M*M<1e-10:break
    assert abs(sum(E)-(n-1))<1e-5
    return E
def counts(a):return np.bincount(np.diff(a)%18//6,minlength=3)
filters=[(),(5,),(5,7)]
for F in filters:
 for r in (1,2):
  for lo in (10,23,52):
   hi=lo+76
   sites=[x for x in range(lo+1,hi+1) if x%3==r and gcd(x,2*prod(F))==1]
   for n in range(2,len(sites)+1):
    exact=sum(counts(c) for c in combinations(sites,n))/comb(len(sites),n)
    assert np.max(abs(exact-mean(lo,hi,r,n,F)))<1e-10
N=10**8
s=np.ones(N//2,dtype=bool);s[0]=False
for x in range(3,isqrt(N)+1,2):
 if s[x//2]:s[x*x//2::x]=False
assert int(s.sum())+1==5761455
out=csv.writer(__import__('sys').stdout,lineterminator='\n')
out.writerow('lo_excluded hi n1 n2 removed obs0 obs6 obs12 mean0 mean6 mean12 delta0 delta6 delta12 TV_per_10000'.split())
for lo,hi in [(10,10**6),(10**6,10**7),(10**7,10**8)]:
 a=2*np.flatnonzero(s[lo//2:hi//2])+lo+1
 groups=[a[a%3==r] for r in (1,2)]
 O=sum(map(counts,groups))
 assert O.sum()==len(a)-2
 for F in filters:
  e=sum(mean(lo,hi,r,len(groups[r-1]),F) for r in (1,2))
  out.writerow([lo,hi,*map(len,groups),'+'.join(map(str,F)) or 'none',*O,*[round(x,6) for x in (*e,*(O-e),5000*sum(abs(O-e))/O.sum())]])
