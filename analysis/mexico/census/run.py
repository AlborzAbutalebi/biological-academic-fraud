"""Read only required columns of INEGI 1995 DATGEN95.dbf and report grouped estimates."""
import zipfile, numpy as np, csv
def read(i):
 z=zipfile.ZipFile(f'{i:02}.zip')
 d=z.read(next(n for n in z.namelist() if n.lower().endswith('datgen95.dbf')))
 n,head,length=[int.from_bytes(d[a:b],'little') for a,b in [(4,8),(8,10),(10,12)]]
 fields=[('flag','S1')]+[(d[k:k+11].split(b'\0')[0].decode(),f'S{d[k+16]}') for k in range(32,head-1,32)]
 assert np.dtype(fields).itemsize==length
 a=np.frombuffer(d,dtype=fields,offset=head,count=n)
 assert (a['flag']==b' ').all()
 return np.stack([np.where(np.char.strip(a[v])==b'',b'-1',a[v]).astype(int) for v in 'P3_5 P3_6 P3_7B TAM_LOC FAC_POB P6_1 P5_4A P5_4B P3_8 P5_6 P5_7 P5_3 ENT FAC_VIV'.split()])
sex,age,birth,town,wt,mar,grade,lvl,res,tech,pre,ever,home,wth=data=np.column_stack([read(i) for i in range(1,33)])
print('total',len(age))
valid=(age>=18)&(age<=65)&(birth>=1)&(birth<=32)
# Per 1,000, rounded source values from Table A2 ordered by official state code
rates=np.array([0,94,48,317,245,250,155,88,88,59,149,114,109,173,63,67,79,160,133,74,96,61,151,151,120,101,122,142,124,234,74,318,102])/100
assert rates.sum().round(2)==42.61
years=np.where(lvl<=1,0,np.array([0,0,0,6,9,9,12,16,0,0])[lvl]+grade)
yr=1995-age
eligible=valid & (wt>0)&(grade!=9)&(ever!=9)
def dummy(x):
 return (x[:,None]==np.unique(x)[1:])
def fit(mask,mode="main",urban=town>=2,w=wt,scho=years,married=np.isin(mar,[1,5]),cohort=yr,rates=rates):
 if mode=="A8":mask=mask&((cohort<1957)|(cohort>1973))
 if mode=="A9":mask=mask&(cohort>=1948)&(cohort<=1978)
 if mode=="A10":mask=mask&urban
 if mode=="A10_home":mask=mask&urban&(birth==home)
 if mode=="A11_home":mask=mask&(birth==home)
 state=(home if mode in ('A11','A11_home') else birth)[mask]
 cohort=cohort[mask]; n=len(state)
 exp=6 if mode=='A6' else 16
 x=rates[state]*np.clip(cohort-1973+exp,0,exp)
 Z=np.column_stack([np.ones(n),dummy(cohort),dummy(state),dummy(urban[mask]),dummy(married[mask]),x])
 if mode=='state_trend':Z=np.column_stack([Z[:,:-1],dummy(state)*(cohort[:,None]-1957),x])
 W=w[mask]; G=Z.T*W
 a=scho[mask]; Y=np.column_stack([a,a<=8,(a>=9)&(a<=10),a>=11,a<6,(a>=6)&(a<=8)])
 M=np.linalg.inv(G@Z)
 b=M@(G@Y)
 e=Y-Z@b
 q=(M[-1]@G)[:,None]*e
 def se(c):
  _,u=np.unique(c,return_inverse=True);g=u.max()+1
  sums=np.array([np.bincount(u,weights=r) for r in q.T])
  return np.sqrt((sums*sums).sum(axis=1)*g/(g-1)*(n-1)/(n-Z.shape[1]))
 assert abs(b[-1,1:4].sum())<1e-9
 return n,b[-1],se(state*10000+cohort),se(state),np.average(Y,weights=W,axis=0)
if __name__=='__main__':
 with open('models.csv','w') as f:
  out=csv.writer(f);out.writerow(('sex','scenario','n','outcome','beta','se_cell','se_state','weighted_mean'))
  for k in [1,2]:
   m=eligible&(sex==k)
   for label,opts in [('main',{}),('omit_skips',{}),('housing_weight',dict(w=wth)),('housing_omit',dict(w=wth)),('married5',dict(married=mar==5)),('mar_categories',dict(married=mar)),('cohort_minus1',dict(cohort=yr-1)),('urban_15000',dict(urban=town>=3)),('alternative_education',dict(scho=years+3*(lvl==5)+(lvl==7))),('no_controls',dict(married=mar*0,urban=town*0)),('all_levels',dict(scho=np.maximum(years,np.where((tech<5)&(tech>=0)&(pre<=3)&(pre>=0),tech+np.array([0,6,9,12,0,0,0,0,0,0])[pre],0))))]+[(label,dict(mode=label)) for label in ['state_trend','A6','A8','A9','A10','A10_home','A11','A11_home']]:
    keep=m
    if label.startswith('housing'): keep=valid&(grade!=9)&(sex==k)
    if label in ('omit_skips','housing_omit'): keep=keep&(lvl!=-1)
    n,b,s,t,y=fit(keep,**opts)
    print(k,label,n,b.round(6),s[0].round(5),t[0].round(5),y.round(5) if label=='main' else '')
    for j,z in enumerate(['years','0-8','9-10','11+','0-5','6-8']):out.writerow([k,label,n,z,b[j],s[j],t[j],y[j]])
 with open('omit_state.csv','w') as f:
  out=csv.writer(f);out.writerow(['sex','omitted_state','n','years_beta','years_state_se','years_cell_se'])
  for k in [1,2]:
   for i in range(1,33):
    n,b,s,t,y=fit(eligible&(sex==k)&(birth!=i))
    out.writerow([k,i,n,b[0],t[0],s[0]])
