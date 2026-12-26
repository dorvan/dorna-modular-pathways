"""Exploratory sensitivity, pooled sorted samples. Python 3 + NumPy."""
import numpy as np
rng=np.random.default_rng(20261224)
obs=np.array([19257,32479,26756])
B=5000
print('numpy',np.__version__,'seed 20261224 B',B)
for primes in [[],[5],[5,7]]:
 E=np.zeros(3);sample=np.zeros((B,3),int)
 for r,n in [(1,39230),(2,39264)]:
  a=np.arange(11,1000001,2);a=a[a%3==r]
  for b in primes:a=a[a%b!=0]
  M=len(a);prob=n*(n-1)/M/(M-1)
  for k in range(1,500):
   E+=prob*np.bincount((a[k:]-a[:-k])%18//6,minlength=3)
   prob*=(M-k-n+1)/(M-k-1)
   if prob*M<1e-12:break
  for i in range(B):
   idx=rng.choice(M,n,replace=False);idx.sort()
   sample[i]+=np.bincount(np.diff(a[idx])%18//6,minlength=3)
 assert np.all(sample.sum(1)==78492)
 sd=sample.std(0,ddof=1)
 print(primes,'analytic',E,'mean',sample.mean(0),'sd',sd,'contrast',(obs-E)/sd,'cov',np.cov(sample.T),flush=True)
