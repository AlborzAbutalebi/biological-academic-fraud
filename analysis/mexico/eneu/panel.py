from pathlib import Path
import numpy as np,pandas as pd
def panel():
 blocks=[];tot=0
 for f in sorted(Path('raw').glob('*.npz')):
  x=np.load(f);tot+=int(x['total'])
  t=(int(f.stem[:4])-1994)*4+int(f.stem[-1])-1
  d=pd.DataFrame({k:x[k] for k in x.files if k not in ['total','esc','anios_esc']})
  d['t']=t;d['spell']=t-d.n_ent+5
  esc=x['esc'].view('u1').reshape(len(d),-1)[:,:2]
  d['code']=100*(esc[:,0].astype('int16')-48)+esc[:,1].astype('int16')-48
  d=d[d.n_ent.between(1,5)].copy()
  key=np.zeros(len(d),dtype='int64')
  for v,base in [('a_met',100),('ent',40),('con',10000),('v_sel',100),('hog',100),('h_mud',100),('r_trh',100),('spell',60)]:
   assert d[v].min()>=0 and d[v].max()<base,(v,d[v].min(),d[v].max())
   key=key*base+d[v].to_numpy()
  d['id']=key
  blocks.append(d[['id','sex','eda','ent','l_nac','e_civ','code','fac','n_ent','t']])
 assert len(blocks)==42
 print('total raw',tot,'kept',sum(map(len,blocks)),flush=True)
 a=pd.concat(blocks,ignore_index=True);del blocks
 print('duplicate keys',a.duplicated(['id','t']).sum(),flush=True)
 first=a.drop_duplicates('id').set_index('id')
 last=a.drop_duplicates('id',keep='last').set_index('id')
 del a
 y=last.join(first[['eda','t','sex','l_nac','n_ent','fac']],rsuffix='_first')
 y['firstyear']=1994+y.t_first//4;y['lastyear']=1994+y.t//4
 y['birth']=y.firstyear-y.eda_first
 y['clean']=(y.sex==y.sex_first)&(y.l_nac==y.l_nac_first)&((y.eda-y.eda_first).between(0,2))
 mapping={100*k+i:b+i for k,b,c in [(1,0,6),(2,6,3),(3,9,3),(4,12,6),(5,16,3),(6,18,3)] for i in range(1,c+1)}
 mapping.update({136:7,236:9,336:10,436:17,536:20,636:22,130:7,230:9,330:10,960:0,961:0,906:1,907:0,908:0})
 y['anios_esc']=y.code.map(mapping)
 print('missing education',y[y.anios_esc.isna()].code.value_counts().head(12),flush=True)
 y=y[y.eda_first.between(18,65)&y.l_nac.between(1,32)&y.anios_esc.between(0,24)&(y.fac>0)].copy()
 y=y.rename(columns={'l_nac':'l_nac_c','e_civ':'e_con'});y['t_loc']=1;y['fac']=y.fac.astype('float64')
 print(y.groupby('sex').agg({'birth':'size','clean':'mean','anios_esc':'mean','n_ent_first':'mean'}),flush=True)
 y.to_pickle('raw/panel.pkl')
if __name__=='__main__':panel()
