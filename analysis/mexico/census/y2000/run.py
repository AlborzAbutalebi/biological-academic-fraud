"""Fit frequency/survey weighted models on exact sufficient statistics from gather.py."""
import numpy as np,csv
arr=np.load('grouped.npy')
mask=arr[0]>0
n,w,years,lp,p,lower,upper=arr[:,mask]
assert np.array_equal(w,lp+p+lower+upper)
Y=np.column_stack([years,lp+p,lower,upper,lp,p])/w[:,None]
sex,birth,age,urban,mar,stay=np.array(np.unravel_index(np.where(mask)[0],(2,32,48,2,2,2)))
sex+=1;birth+=1;age+=18
yr=2000-age
rates=np.array([0,94,48,317,245,250,155,88,88,59,149,114,109,173,63,67,79,160,133,74,96,61,151,151,120,101,122,142,124,234,74,318,102])/100
def dummy(x):return x[:,None]==np.unique(x)[1:]
def fit(k,mode='main',omit=0):
 m=(sex==k)&(birth!=omit)
 cohort=yr-(mode=='cohort_minus1')
 if mode=='A8':m &= (cohort<1957)|(cohort>1973)
 if mode=='A9':m &= (cohort>=1948)&(cohort<=1978)
 if mode.startswith('A10'):m &= urban==1
 if mode.endswith('home'):m &= stay==1
 state=birth[m]
 cohort=cohort[m]
 N=int(n[m].sum())
 exp=6 if mode=='A6' else 16
 x=rates[state]*np.clip(cohort-1973+exp,0,exp)
 cols=[np.ones(len(x)),dummy(cohort),dummy(state)]
 if mode!='no_controls':cols.extend([dummy(urban[m]),dummy(mar[m])])
 if mode=='state_trend':cols.append(dummy(state)*(cohort[:,None]-1957))
 Z=np.column_stack([*cols,x]);G=Z.T*w[m]
 M=np.linalg.inv(G@Z)
 b=M@(G@Y[m])
 q=(M[-1]@G)[:,None]*(Y[m]-Z@b)
 def se(c):
  _,u=np.unique(c,return_inverse=True);g=u.max()+1
  sums=np.array([np.bincount(u,weights=r) for r in q.T])
  return np.sqrt((sums*sums).sum(axis=1)*g/(g-1)*(N-1)/(N-Z.shape[1]))
 assert abs(b[-1,1:4].sum())<1e-9
 return N,b[-1],se(state*10000+cohort),se(state),np.average(Y[m],weights=w[m],axis=0)
if __name__=='__main__':
 with open('models.csv','w') as f:
  out=csv.writer(f);out.writerow(('sex','scenario','n','outcome','beta','se_cell','se_state','weighted_mean'))
  for k in [1,2]:
   for label in ['main','state_trend','no_controls','cohort_minus1','A6','A8','A9','A10','A10_home','A11_home']:
    N,b,s,t,y=fit(k,label)
    print(k,label,N,b.round(6),s[0].round(5),t[0].round(5),y.round(5) if label=='main' else '')
    for j,z in enumerate(['years','0-8','9-10','11+','0-5','6-8']):out.writerow([k,label,N,z,b[j],s[j],t[j],y[j]])
 with open('omit_state.csv','w') as f:
  out=csv.writer(f);out.writerow(['sex','omitted_state','n','years_beta','years_state_se','years_cell_se'])
  for k in [1,2]:
   for i in range(1,33):
    N,b,s,t,y=fit(k,omit=i)
    out.writerow([k,i,N,b[0],t[0],s[0]])
