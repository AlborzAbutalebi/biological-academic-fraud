"""Run from analysis/mexico. Reconcile the two implementations and the cross-survey summary."""
import pandas as pd, numpy as np
from pathlib import Path
x=pd.read_csv('comparison.csv')
z=pd.concat([pd.read_csv('enoe/'+f+'.csv') for f in ['influence','extra']])
z.source=z.source.replace({'Census00':'2000','Conteo95':'1995'})
deletes=z[z.omitted>0]
assert len(deletes)==320 and (deletes.beta>0).all()
assert x.N.sum()==10371872 and (x.cell_lo>0).all() and (x.state_lo<0).all()
for r in x.itertuples():
 k=r.dataset
 sex=1 if r.sex=='men' else 2
 v=z[(z.source==k)&(z.sex==sex)&(z.model=='full')]
 assert v.omitted.nunique()==33 and v.loc[v.beta.idxmin()].omitted==9
 b=v[v.omitted==0].iloc[0]
 if k.isdigit():
  f='census/'+('y2000/' if k=='2000' else '')
  d=pd.read_csv(f+'models.csv').rename(columns={'se_cell':'cluster_se','se_state':'state_se'})
  d=d[d.scenario=='main']
  alt=pd.read_csv(f+'omit_state.csv')
  assert np.allclose(alt.loc[alt.sex==sex,'years_beta'],v[v.omitted>0].sort_values('omitted').beta,atol=1e-9,rtol=0)
 else:
  d=pd.read_csv(k.lower()+'/estimates.csv')
  d=d[(d.spec=='base')&(d.table=='A3')]
 m=d[(d.sex==sex)&(d.outcome=='years')].iloc[0]
 assert np.allclose([b.n,b.beta,b.cell,b.state],[m.n,m.beta,m.cluster_se,m.state_se],rtol=0,atol=1e-9),(k,sex)
 assert np.isclose(b.beta*21.28,r.scaled)
 print(k,sex,int(m.n),round(b.beta,7),round(b.state,7),'pass')
q=pd.read_csv('category.csv')
assert len(q)==30 and ((q.table=='A3')!=q.nearer6to8).all()
assert (q[q.table!='A3'].zero8<0).all() and (q.years>0).all()
print('All 10 estimates and 20 SEs reconciled to 1e-9. All 320 deletion fits positive, each minimum at 09. All 30 category checks passed.')
