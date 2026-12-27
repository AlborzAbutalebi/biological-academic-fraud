from pathlib import Path
import pandas as pd
from scipy.stats import t
import numpy as np
a=pd.read_csv('influence.csv')
if Path('extra.csv').exists():a=pd.concat([a,pd.read_csv('extra.csv')],ignore_index=True)
a.source=a.source.replace({'Census00':'2000','Conteo95':'1995'})
ref=pd.read_csv('../04b/sex.csv');ref=ref[ref.outcome=='Years'].set_index('dataset')
lst=[]
for k in ['1995','2000','ENE','ENEU','ENOE']:
 for sex in [1,2]:
  z=a[(a.source==k)&(a.sex==sex)]
  if not len(z): continue
  r=z[(z.model=='full')&(z.omitted==0)].iloc[0]
  omit=z[z.omitted==9].iloc[0];pre=z[z.model=='placebo'].iloc[0]
  trend=z[z.model=='linear'].iloc[0]
  pub=ref.loc[k,'men' if sex==1 else 'women']
  scale=1.33*16
  lst.append(dict(dataset=k,sex=['men','women'][sex-1],N=r.n,b_paper=pub,b=r.beta,scaled_paper=pub*scale,scaled=r.beta*scale,cell_lo=(r.beta-1.96*r.cell)*scale,cell_hi=(r.beta+1.96*r.cell)*scale,state_lo=(r.beta-t.ppf(.975,31)*r.state)*scale,state_hi=(r.beta+t.ppf(.975,31)*r.state)*scale,p_state=r.p_state,p_wild=r.p_wild,drop09=omit.beta*scale,drop09_cell_t=omit.beta/omit.cell,shrink=100*(1-omit.beta/r.beta),linear=trend.beta*scale,linear_p=trend.p_state,pre_p=pre.p_state))
out=pd.DataFrame(lst)
out.to_csv('../comparison.csv',index=False)
print(out.round(4).to_string(index=False))
