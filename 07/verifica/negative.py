"""Run from this directory. Optional additional arguments are compiled checker paths."""
from pathlib import Path
import tempfile,sys,subprocess
rows=Path('arithmetic.tsv').read_text().splitlines()
bad=list(rows);j=next(i for i,s in enumerate(rows) if s.startswith('dr9\t0\t'));bad[j]='dr9\t0\t0'
tests=[rows,rows+['other\t0\t1'],rows+['oops'],rows[:1]+rows[:1]+rows[2:],bad,rows[:-1]]
for cmd in [[sys.executable,'check.py']]+[[p] for p in sys.argv[1:]]:
 with tempfile.TemporaryDirectory() as d:
  p=Path(d)/'data.tsv'
  for i,t in enumerate(tests):
   p.write_text('\n'.join(t)+'\n')
   r=subprocess.run(cmd+[str(p)],capture_output=True)
   if (r.returncode==0)!=(i==0):raise RuntimeError((cmd,i,r.stderr))
 print(cmd,'original accepted, 5 altered inputs rejected')
