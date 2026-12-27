import zipfile,struct,numpy as np,re
from pathlib import Path
cols='ent con v_sel hog h_mud r_trh sex eda l_nac e_civ c_res n_ent t_loc ur fac anios_esc e_con status a_met pan mun clase1'.split()
for p in sorted(Path('raw').glob('*.zip')):
 z=zipfile.ZipFile(p)
 for f in z.namelist():
  m=re.search(r'/ene([1-4])\d\d.dbf',f,re.I)
  if not m:continue
  out=p.with_name(p.stem+m[1]+'.npz')
  
  data=z.read(f)
  n,r,l=struct.unpack_from('<IHH',data,4)
  a=np.frombuffer(data,'u1',offset=r,count=n*l).reshape(n,l)
  fields={};off=1
  for i in range(32,r-31,32):
   name=data[i:i+11].rstrip(b'\x00').decode().lower();w=data[i+16];fields[name]=(off,w);off+=w
  assert off==l
  def get(k):
   if k not in fields:return np.full(n,-1,dtype=np.int32)
   i,w=fields[k]
   if k=='anios_esc':
    tmp=a[:,i:i+w].copy().view('S'+str(w)).ravel()
    tmp[tmp==b' ']=-1
    return tmp.astype(float).astype('int32')
   x=np.zeros(n,dtype='int32')
   for q in range(i,i+w):x=10*x+np.where(a[:,q]==32,0,a[:,q].astype('int32')-48)
   return x
  d={k:get(k) for k in cols}
  i,w=fields['esc']
  d['level']=a[:,i].astype('int32')-48
  d['grade']=a[:,i+1].astype('int32')-48
  ok=(d['eda']>=16)&(d['eda']<=68)
  np.savez(out,**{k:v[ok] for k,v in d.items()},total=n)
  print(out,n,ok.sum(),d['status'].min(),d['status'].max(),d['e_con'].max(),d['anios_esc'][ok].mean(),flush=True)
