from fractions import Fraction as F
from itertools import combinations
from math import log
# M=2. Y is the share of anchor-inclusive steps divisible by 3
points=[]
for n in (1,2):
 for A in combinations((1,2),n):
  K=[b-a for a,b in zip((0,)+A,A)]
  points.append((log(n),sum(k%3==0 for k in K)/n))
assert len(set(x for x,y in points))==2 and all(y==0 for x,y in points)
u=F(1,2)
print(points,'slope = 0','tGprime =',-(1-u)*(2*u+u*u)/(1+u+u*u)**2)
