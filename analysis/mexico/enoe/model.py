"""Independent ENOE reconstruction. Run after prepare.py in this directory."""
import pandas as pd, numpy as np
from pathlib import Path
rates=np.array([np.nan,94,48,317,245,250,155,88,88,59,149,114,109,173,63,67,79,160,133,74,96,61,151,151,120,101,122,142,124,234,74,318,102])/100
def panel():
 blocks=[];tot=0
 for j,f in enumerate(sorted(Path('raw').glob('*.npz'))):
  x=np.load(f);tot+=int(x['total'])
  d=pd.DataFrame({k:x[k] for k in x.files if k!='total'})
  d['t']=j;d['spell']=j-d.n_ent+5
  blocks.append(d)
 print('Raw records',tot,'retained interviews',sum(map(len,blocks)),flush=True)
 a=pd.concat(blocks,ignore_index=True); del blocks
 key=np.zeros(len(a),dtype='int64')
 for v,base in [('ent',40),('con',10000),('v_sel',100),('n_hog',20),('h_mud',20),('n_ren',100),('spell',30)]:
  assert a[v].min()>=0 and a[v].max()<base,(v,a[v].min(),a[v].max())
  key=key*base+a[v].to_numpy()
 print('Within-quarter repeated keys',pd.Series(key*20+a.t).duplicated().sum())
 a['id']=key
 first=a.drop_duplicates('id').set_index('id')
 last=a.drop_duplicates('id',keep='last').set_index('id')
 del a
 y=last.join(first[['eda','t','sex','l_nac_c','n_ent','fac']],rsuffix='_first')
 y['firstyear']=2005+y.t_first//4;y['lastyear']=2005+y.t//4
 y['birth']=y.firstyear-y.eda_first
 y['clean']=(y.sex==y.sex_first)&(y.l_nac_c==y.l_nac_c_first)&((y.eda-y.eda_first).between(0,2))
 print('spells',len(y),'inconsistent',sum(~y.clean))
 y=y[y.eda_first.between(18,65)&y.l_nac_c.between(1,32)&y.anios_esc.between(0,24)&(y.fac>0)].copy()
 print(y.groupby('sex').agg({'birth':'size','clean':'mean','anios_esc':'mean','n_ent_first':'mean'}))
 return y
def fit(y,sex,spec,table):
 d=y[y.sex==sex].copy()
 if spec=='clean':d=d[d.clean]
 if spec=='reported':d=d[(d.nac_anio-d.birth).abs()<=1];d['birth']=d.nac_anio
 if spec=='lastage':d['birth']=d.lastyear-d.eda
 if spec=='balanced':d=d[(d.n_ent_first==1)&(d.n_ent==5)]
 if spec=='firstweight':d['fac']=d.fac_first
 if spec=='unweighted':d['fac']=1
 d['state']=d.ent if table=='A11' else d.l_nac_c
 d['year']=d.lastyear if spec=='lastyear' else d.firstyear
 d['urban']=(d.t_loc<= (2 if spec=='urban15k' else 3)).astype(int)
 d['married']=d.e_con.isin([1,5]).astype(int) if spec!='maritalFE' else d.e_con
 if table=='A8':d=d[(d.birth<1957)|(d.birth>1973)]
 if table=='A9':d=d[d.birth.between(1948,1978)]
 if table=='A10':d=d[d.urban==1]
 a=d.anios_esc
 out=['years','zero5','six8','zero8','nine10','elevenplus']
 for k,v in zip(out,[a,a<6,a.between(6,8),a<=8,a.between(9,10),a>=11]):d[k]=v*d.fac
 n=len(d)
 # Collapse identical design rows, preserving WLS estimates and grouped score sums.
 g=d.groupby(['state','birth','year','married','urban'])[['fac']+out].sum().reset_index()
 w=g.fac.to_numpy();Y=g[out].to_numpy()/w[:,None]
 cap=6 if table=='A6' else 16
 exposure=rates[g.state]*np.clip(g.birth.to_numpy()-(1973-cap),0,cap)
 Z=pd.get_dummies(g[['state','birth','year','married','urban']].astype(str),drop_first=True,dtype=float).to_numpy()
 X=np.column_stack((exposure,np.ones(len(g)),Z))
 inv=np.linalg.inv(X.T@(X*w[:,None]));co=inv@(X.T@(Y*w[:,None]))
 score=(Y-X@co)*((X@inv[:,0])*w)[:,None]
 def se(key):
  s=pd.DataFrame(score).groupby(np.asarray(key)).sum().values;G=len(s)
  return (np.sum(s*s,axis=0)*G/(G-1)*(n-1)/(n-X.shape[1]))**.5
 std=se(g.state*10000+g.birth);alt=se(g.state)
 assert abs(co[0,3:].sum())<1e-8 and abs(co[0,1]+co[0,2]-co[0,3])<1e-8
 return [dict(sex=sex,spec=spec,table=table,n=n,outcome=k,beta=b,cluster_se=s,state_se=t,weighted_mean=m) for k,b,s,t,m in zip(out,co[0],std,alt,np.average(Y,axis=0,weights=w))]
if __name__=='__main__':
 y=panel()
 results=[]
 for sex in [1,2]:
  for spec in ['base','reported','lastage','clean','maritalFE','lastyear','balanced','unweighted','urban15k','firstweight']:
   for table in (['A3','A6','A8','A9','A10','A11'] if sex==1 and spec=='base' else ['A3']):
    results+=fit(y,sex,spec,table)
 df=pd.DataFrame(results);df.to_csv('estimates.csv',index=False)
 print(df[df.outcome=='years'].round(6).to_string(index=False))
 print(df[(df.sex==1)&(df.spec=='base')].pivot(index='table',columns='outcome',values='beta').round(6))
