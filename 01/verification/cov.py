"""Run from root of Cristoni & Dorna 23839724."""
import sys,os,json,numpy as np
sys.path.insert(0,os.getcwd())
import errors_v2 as e
base=e.window_stats
rows=[]
def capture(cnt,los,his,models):
 ref=base(cnt,los,his,models)
 n=cnt.sum(1)
 w=n/n.sum()
 f=cnt/n[:,None]
 def matrix(x):
  y=x-w@x
  c=(y.T*w)@y/(len(n)-1)
  return c/np.sqrt(np.outer(c.diagonal(),c.diagonal()))
 a,b=matrix(f),matrix(f-models['Sinf'])
 assert abs(b[0,1]-ref['Sinf']['corr01'])<1e-10
 rows.append(dict(q=cnt.shape[1],lo=int(min(los)),hi=int(max(his)),chunks=len(n),raw=a.tolist(),residual=b.tolist(),delta=abs(a[0,1]-b[0,1])))
 return ref
e.window_stats=capture
e.run_mod3()
e.run_mod5()
assert len(rows)==17
print(json.dumps(rows,indent=2))
