from pathlib import Path
import pandas as pd,numpy as np
def panel():
 blocks=[];total=0
 keys='ent a_met con v_sel hog h_mud r_trh'.split()
 for j,f in enumerate(sorted(Path('raw').glob('*.npz')),1):
  x=np.load(f);total+=int(x['total']);d=pd.DataFrame({k:x[k] for k in x.files if k!='total'})
  d=d[(d.e_con>0)&(d.n_ent.between(1,5))].copy()
  d['t']=j;d['spell']=j-d.n_ent+5
  assert d.spell.min()>=0
  key=np.zeros(len(d),dtype='int64')
  for v,base in zip(keys+['spell'],[40,255,10000,1000,100,100,100,30]):
   assert d[v].min()>=0 and d[v].max()<base,(v,d[v].min(),d[v].max())
   key=key*base+d[v].to_numpy()
  d['id']=key
  print(f,len(d),d.id.duplicated().sum(),flush=True)
  blocks.append(d[['id','level','grade','anios_esc','clase1','ent','t','sex','eda','l_nac','n_ent','fac','e_con','t_loc']])
 assert len(blocks)==19
 a=pd.concat(blocks,ignore_index=True);del blocks
 print('Raw total',total,'retained',len(a),'class2',sum(a.clase1==2),'class2_nonzero',sum((a.clase1==2)&(a.anios_esc!=0)),flush=True)
 act=a[a.clase1==1].groupby(['level','grade','anios_esc']).size().reset_index(name='n')
 act.to_csv('mapping.csv',index=False)
 mp=act.sort_values('n').drop_duplicates(['level','grade'],keep='last')
 mp=dict(zip(mp.level*100+mp.grade,mp.anios_esc))
 first=a.drop_duplicates('id').set_index('id')
 last=a.drop_duplicates('id',keep='last').set_index('id')
 del a
 y=last.join(first[['eda','t','sex','l_nac','n_ent','fac']],rsuffix='_first')
 y['firstyear']=2000+y.t_first//4;y['lastyear']=2000+y.t//4
 y['birth']=y.firstyear-y.eda_first
 y['clean']=(y.sex==y.sex_first)&(y.l_nac==y.l_nac_first)&((y.eda-y.eda_first).between(0,2))
 y['direct']=y.anios_esc
 y['anios_esc']=(y.level*100+y.grade).map(mp)
 print('spells',len(y),'inconsistent',sum(~y.clean),'missing',y.anios_esc.isna().sum(),flush=True)
 y=y[y.eda_first.between(18,65)&y.l_nac.between(1,32)&y.anios_esc.between(0,24)&(y.fac>0)].copy()
 y['l_nac_c']=y.l_nac
 print(y.groupby('sex').agg({'birth':'size','clean':'mean','anios_esc':'mean','n_ent_first':'mean'}))
 y['state']=y.l_nac;y['year']=y.firstyear;y['urban']=(y.t_loc<=3).astype(int);y['married']=y.e_con.isin([1,5]).astype(int)
 y['wy']=y.fac*y.anios_esc
 y.groupby(['sex','state','birth','year','urban','married']).agg(n=('fac','size'),w=('fac','sum'),wy=('wy','sum')).reset_index().to_csv('groups.csv',index=False)
 return y
