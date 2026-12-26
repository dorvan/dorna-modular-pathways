"""Standard library only. Reconstruct the arithmetic fixture."""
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
