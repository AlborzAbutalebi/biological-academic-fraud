"""Aggregate just the survey columns required for weighted cohort regressions."""
import zipfile, numpy as np, pathlib, time
from collections import defaultdict
def read(i):
 z=zipfile.ZipFile(f'{i:02}.zip')
 d=z.read(next(n for n in z.namelist() if n.split('/')[-1].lower().startswith('per_f')))
 n,head,length=[int.from_bytes(d[a:b],'little') for a,b in [(4,8),(8,10),(10,12)]]
 fields=[('flag','S1')]+[(d[k:k+11].split(b'\0')[0].decode(),f'S{d[k+16]}') for k in range(32,head-1,32)]
 assert np.dtype(fields).itemsize==length
 a=np.frombuffer(d,dtype=fields,offset=head,count=n)
 assert (a['flag']==b' ').all()
 age=a['EDAD'].astype(np.int32)
 m=(age>=18)&(age<=65)
 a=a[m];age=age[m]
 sex,birth,town,wt,mar,years,home=[a[v].astype(np.int32) for v in 'SEXO LNACEDO_C TAM_LOC FACTOR ESTCON ESCOACUM ENT'.split()]
 male=(sex==1)&(birth>=1)&(birth<=32)&(wt>0)
 female=(sex==2)&(birth>=1)&(birth<=32)&(wt>0)
 lv=a['NIVELACAD'].astype(np.int32)
 for msk in (male,female):
  print('flow',i,msk.sum(),(msk&(lv!=90)).sum(),(msk&(years!=99)).sum(),(msk&(mar!=9)).sum(),(msk&(lv!=90)&(mar!=9)).sum())
 m=(birth>=1)&(birth<=32)&(years>=0)&(years<=24)&(wt>0)
 print(i,n,m.sum(),flush=True)
 key=np.ravel_multi_index((sex[m]-1,birth[m]-1,age[m]-18,(town[m]>1).astype(int),np.isin(mar[m],[5,6,7]).astype(int),(home[m]==birth[m]).astype(int)),dims)
 y=years[m]
 out=np.stack([np.bincount(key,weights=r,minlength=np.prod(dims)) for r in [np.ones(len(y)),wt[m],wt[m]*y,wt[m]*(y<6),wt[m]*((y>=6)&(y<=8)),wt[m]*((y>=9)&(y<=10)),wt[m]*(y>=11)]])
 return out
dims=(2,32,48,2,2,2)
acc=sum(read(i) for i in range(1,33))
np.save('legal.npy',acc)
