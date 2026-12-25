"""Standard library only. Reconstruct the arithmetic fixture and check the upper boundaries."""
import csv,math,sys
def root(x):
 x=abs(x)
 while x>9:x=sum(map(int,str(x)))
 return x or 9
def fib(n):
 return sum(math.comb(n-1-k,k) for k in range((n-1)//2+1))%9
expect={(key,i):func(i) for key,func,start,end in [('dr9',root,-50,201),('dr9_canon',lambda x:root(x)%9,-50,201),('fib_mod9',fib,0,48),('pisano24',fib,0,24)] for i in range(start,end)}
actual={}
for row in csv.reader(open(sys.argv[1]),delimiter='\t'):
 key,i,v=row;k=(key,int(i))
 if k in actual:raise ValueError(k)
 actual[k]=int(v)
if actual!=expect:raise ValueError('table differs')
print(len(actual),'checked')
def prime(p):return all(p%i for i in range(2,math.isqrt(p)+1))
for hi,inside,archived in [(10**7,[150042,234803,201234],[150042,234804,201235]),(10**8,[1347498,1999555,1749821],[1347500,1999555,1749821])]:
 out=inside.copy()
 for r in (1,2):
  x=next(p for p in range(hi-1,hi-10000,-1) if p%3==r and prime(p))
  y=next(p for p in range(hi+1,hi+10000) if p%3==r and prime(p))
  out[(y-x)%18//6]+=1
  print(hi,r,x,y,(y-x)%18)
 assert out==archived
 print('reconciled',out)
