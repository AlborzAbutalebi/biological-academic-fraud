"""Independent schooling refit, state-deletion, restricted wild cluster bootstrap-t and trend sensitivity."""
from model import panel, rates
import pandas as pd,numpy as np,os,sys
from scipy.stats import t
from pathlib import Path
def estimate(d,source,sex,kind='full',omit=0):
 if omit:d=d.loc[d.state!=omit]
 if kind=='placebo':d=d.loc[d.birth<=1956]
 d=d.reset_index(drop=True)
 n=d.n.sum();w=d.w.to_numpy()
 y=d.wy.to_numpy()/w
 s=d.state.to_numpy();b=d.birth.to_numpy()
 controls=pd.get_dummies(d[['state','birth','year','urban','married']].astype(str),drop_first=True,dtype=float)
 a=np.column_stack([np.ones(len(d)),controls])
 if kind=='linear':a=np.column_stack([a,pd.get_dummies(d.state,drop_first=True,dtype=float).values*(b[:,None]-1960)])
 x=rates[s]*((b-1956) if kind=='placebo' else np.clip(b-1957,0,16))
 X=np.column_stack((x,a))
 inv=np.linalg.inv(X.T@(w[:,None]*X))
 fit=inv@(X.T@(w*y))
 h=w*(X@inv[:,0])
 resid=y-X@fit
 def se(group):
  v=pd.Series(h*resid).groupby(group).sum().values;G=len(v)
  return np.sqrt(G/(G-1)*(n-1)/(n-X.shape[1])*(v@v))
 cell=se(s*10000+b);state=se(s)
 G=len(np.unique(s)); p=2*t.sf(abs(fit[0]/state),G-1)
 ans=dict(source=source,sex=sex,model=kind,omitted=omit,n=n,beta=fit[0],cell=cell,state=state,p_state=p)
 if omit:return ans
 # Residuals under zero effect. Project clusterwise scores to get bootstrap studentizers.
 e0=y-a@np.linalg.solve(a.T@(w[:,None]*a),a.T@(w*y))
 U=pd.DataFrame(X*(w*e0)[:,None]).groupby(s).sum().values
 D=pd.DataFrame(X*h[:,None]).groupby(s).sum().values
 H=inv@U.T
 draws=np.random.default_rng(23690).choice([-1.,1.],size=(G,19999))
 score=(np.diag(H[0])-D@H)@draws
 Tstar=(H[0]@draws)/np.sqrt((score**2).sum(axis=0)*G/(G-1)*(n-1)/(n-X.shape[1]))
 # identity draws should reproduce original fit and its state clustered SE
 assert abs(H[0].sum()-fit[0])<1e-8
 assert abs(np.linalg.norm(H[0]-D@H.sum(axis=1))*np.sqrt(G/(G-1)*(n-1)/(n-X.shape[1]))-state)<1e-8
 ans['p_wild']=(1+sum(abs(Tstar)>=abs(fit[0]/state)))/20000
 return ans
def group(s,b,year,urban,married,w,y):
 return pd.DataFrame(dict(state=s,birth=b,year=year,urban=urban,married=married,w=w,wy=w*y,n=1)).groupby(['state','birth','year','urban','married'],as_index=False).sum()
def analyze(src,sex,g):
 res=[estimate(g,src,sex,k) for k in ['full','linear','placebo']]
 res.extend(estimate(g,src,sex,'full',i) for i in range(1,33))
 return res
if __name__=='__main__':
 rows=[]
 root=Path.cwd()
 sys.path.insert(0,str(root.parent/'census'))
 os.chdir(root.parent/'census')
 import run as c
 os.chdir(root)
 for sex in [1,2]:
  m=c.eligible&(c.sex==sex)
  rows+=analyze('Conteo95',sex,group(c.birth[m],c.yr[m],1995,c.town[m]>=2,np.isin(c.mar[m],[1,5]),c.wt[m],c.years[m]))
 arr=np.load(root.parent/'census/y2000/grouped.npy')
 mask=arr[0]>0
 n,w,wy=arr[:3,mask]
 sex0,birth,age,urban,mar,stay=np.array(np.unravel_index(np.where(mask)[0],(2,32,48,2,2,2)))
 frame=pd.DataFrame(dict(state=birth+1,birth=1982-age,urban=urban,married=mar,year=2000,n=n.astype(int),w=w,wy=wy))
 for sex in [1,2]:
  rows+=analyze('Census00',sex,frame[sex0==sex-1])
 y=panel()
 for sex in [1,2]:
  d=y[y.sex==sex]
  rows+=analyze('ENOE',sex,group(d.l_nac_c,d.birth,d.firstyear,d.t_loc<=3,d.e_con.isin([1,5]),d.fac,d.anios_esc))
 r=pd.DataFrame(rows);r.to_csv('influence.csv',index=False)
 print(r[r.omitted.isin([0,9])].round(6).to_string(index=False))
 print(r[r.omitted>0].groupby(['source','sex']).beta.agg(['min','max']))
