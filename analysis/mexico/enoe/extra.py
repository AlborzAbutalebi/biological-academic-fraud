"""Run from enoe after ENE/ENEU summaries are saved."""
from influence import *
rows=[]
for source in ['ENE','ENEU']:
 f=Path('..')/source.lower()/'groups.csv'
 if not f.exists():continue
 d=pd.read_csv(f)
 for sex in [1,2]:
  a=d[d.sex==sex]
  assert a.state.nunique()==32
  for mode in ['full','linear','placebo']:
   rows.append(estimate(a,source,sex,mode))
  rows.extend(estimate(a,source,sex,'full',j) for j in range(1,33))
  print(source,sex,flush=True)
pd.DataFrame(rows).to_csv('extra.csv',index=False)
