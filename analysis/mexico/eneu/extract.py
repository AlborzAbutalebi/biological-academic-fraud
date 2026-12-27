from parse import dbf
from concurrent.futures import ProcessPoolExecutor
import pandas as pd,numpy as np,pathlib,zipfile
def run(y):
 z=zipfile.ZipFile(f'raw/{y}.zip')
 for f in z.namelist():
  if not(f.lower().endswith('.dbf') and f.lower().split('/')[1][:3] in ['may','ene']):continue
  q=int(f[5]);dst=pathlib.Path(f'raw/{y}{q}.npz')
  if dst.exists():continue
  a=dbf(z,f);nr=len(a)
  if 'l_nac' not in a.dtype.names:print('no birth state',f,flush=True);continue
  a=a[(a['c_res']==b'1')|(a['c_res']==b'3')]
  d={}
  for k in 'a_met ent con v_sel hog h_mud r_trh sex eda n_ent l_nac fac e_civ anios_esc'.split():
   if k not in a.dtype.names: d[k]=np.full(len(a),-1,dtype='int16');continue
   try:d[k]=a[k].astype('int16')
   except ValueError:d[k]=pd.to_numeric(pd.Series(a[k]),errors='coerce').fillna(-1).to_numpy(dtype='int16')
  d['esc']=a['esc']
  mask=(d['eda']>=16)&(d['eda']<=68)
  np.savez(dst,**{k:v[mask] for k,v in d.items()},total=nr)
  print(f,nr,mask.sum(),d['anios_esc'].mean(),flush=True)
if __name__=='__main__':
 with ProcessPoolExecutor(3) as pool:list(pool.map(run,range(2004,1993,-1)))
