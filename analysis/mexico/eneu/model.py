"""Independent ENEU reconstruction. Run after panel.py in this directory."""
import pandas as pd, numpy as np
from pathlib import Path
rates=np.array([np.nan,94,48,317,245,250,155,88,88,59,149,114,109,173,63,67,79,160,133,74,96,61,151,151,120,101,122,142,124,234,74,318,102])/100
def fit(y,sex,spec,table):
 d=y[y.sex==sex].copy()
 if spec!='all':d=d[d.clean].copy()
 if spec=='drop09':d=d[d.l_nac_c!=9].copy()
 if spec=='terminal19':d.loc[d.code==436,'anios_esc']=19
 if spec=='late':d=d[d.firstyear>=2001].copy()
 if spec=='early':d=d[d.lastyear<=1999].copy()
 if spec=='lastage':d['birth']=d.lastyear-d.eda
 if spec=='balanced':d=d[(d.n_ent_first==1)&(d.n_ent==5)]
 if spec=='firstweight':d['fac']=d.fac_first
 if spec=='unweighted':d['fac']=1
 d['state']=d.ent if table=='A11' else d.l_nac_c
 d['year']=d.lastyear if spec=='lastyear' else d.firstyear
 d['urban']=(d.t_loc<= (2 if spec=='urban15k' else 3)).astype(int)
 d['married']=d.e_con.isin([2,3]).astype(int) if spec!='maritalFE' else d.e_con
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
 std=se(g.state.astype(int)*10000+g.birth);alt=se(g.state)
 assert abs(co[0,3:].sum())<1e-8 and abs(co[0,1]+co[0,2]-co[0,3])<1e-8
 return [dict(sex=sex,spec=spec,table=table,n=n,outcome=k,beta=b,cluster_se=s,state_se=t,weighted_mean=m) for k,b,s,t,m in zip(out,co[0],std,alt,np.average(Y,axis=0,weights=w))]
if __name__=='__main__':
 y=pd.read_pickle('raw/panel.pkl')
 q=y[y.clean].copy()
 q['urban']=1;q['married']=q.e_con.isin([2,3]).astype(int);q['state']=q.l_nac_c;q['year']=q.firstyear
 q['wy']=q.anios_esc*q.fac;q['n']=1;q['w']=q.fac
 q.groupby(['sex','state','birth','year','urban','married'])[['n','w','wy']].sum().reset_index().to_csv('groups.csv',index=False)
 del q
 results=[]
 for spec in ['base','drop09','all','terminal19','lastage','maritalFE','lastyear','balanced','unweighted','firstweight','early','late']:
  for sex in [1,2]:
   for table in (['A3','A6','A8','A9','A11'] if sex==1 and spec=='base' else ['A3']):
    rec=fit(y,sex,spec,table)
    print(rec[0],flush=True);results+=rec
  pd.DataFrame(results).to_csv('estimates.csv',index=False)
