"""Finite checks for the Cristoni-Cristoni / Cristoni-Dorna correspondence for modular paths."""
from math import isqrt
from collections import Counter
import json,random
N=10**6
s=bytearray([1])*(N+1)
for i in range(2,isqrt(N)+1):
 if s[i]:s[i*i::i]=bytes((N-i*i)//i+1)
P=[i for i in range(11,N+1) if s[i]]
assert len(P)==78494
def check(A,r):
 v=[8]
 for i,p in enumerate(A,1):
  v.append(1+(v[-1]+1+(p-1)%9-1)%9)
  assert (v[i]-v[i-1])%9==p%9 and (v[i]%3==0)==((17+i*r)%3==0)
 h=Counter()
 for i in range(1,len(A)):
  d=(v[i+1]-2*v[i]+v[i-1])%9
  g=(A[i]-A[i-1])%18
  assert {0:0,6:6,3:12}[d]==g
  h[g]+=1
 return dict(n=len(A),nodes=sum(x%3==0 for x in v[1:]),transitions=dict(sorted(h.items())))
out={}
for r in (1,2):
 A=[p for p in P if p%3==r]
 B=A.copy()
 random.Random(20261223+r).shuffle(B)
 C=[p for p in range(11,N+1,2) if p%3==r and not s[p]][:len(A)]
 out[r]=dict(primes=check(A,r),shuffle=check(B,r),odd_composites=check(C,r))
for q in (3,5,7):
 total=0
 for r in range(1,q):
  A=[p for p in P if p%q==r]
  v=[0]
  for p in A:v.append((v[-1]+p)%(q*q))
  seen={}
  for i,(a,b) in enumerate(zip(A,A[1:])):
   z=(b-a)//(2*q)%q
   assert (v[i+2]-2*v[i+1]+v[i])%(q*q)==2*q*z%(q*q)
   total+=1
   key=(a%9,b%9)
   if q>3 and key in seen and seen[key][-1]!=z:out.setdefault(q,[seen[key],(a,b,z)])
   seen[key]=(a,b,z)
 out['tested'+str(q)]=total
for r in (1,2):
 c=Counter(p%9 for p in P if p%3==r)
 n=sum(c.values())
 out[r]['counts']=dict(sorted(c.items()))
 out[r]['expected']={g:sum(v*(c[(a+g)%9]-int(g==0)) for a,v in c.items())/n for g in (0,6,12)}
print(json.dumps(out,indent=2))
