from collections import Counter
import itertools,math
periods=Counter()
for x,y in itertools.product(range(9),repeat=2):
 a,b=x,y
 for k in range(1,25):
  a,b=b,(a+b)%9
  if (a,b)==(x,y):periods[k]+=1;break
assert periods=={1:1,8:8,24:72}
for n in range(-200,201):
 c=abs(n)%9
 d=9 if n==0 else 1+(abs(n)-1)%9
 assert (c+8)%9+1==d and d%9==c
for q in (3,5,7,11,13,17,19,23):
 for m in range(1,501):
  obs={};ok=True
  for k in range(1,m+2):
   z=(2*q*k)%m
   if obs.setdefault(z,k%q)!=k%q:ok=False;break
  assert ok==(m%(q*q)==0)
print(periods,'401 conversions, 4000 finite encoding checks')
