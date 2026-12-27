import zipfile,numpy as np,struct,pathlib
def dbf(z,f):
 b=z.read(f);n,h,l=struct.unpack_from('<IHH',b,4)
 off=[1];names=['flag'];fmts=['S1']
 for i in range(32,h-1,32):
  names.append(b[i:i+11].split(b'\0')[0].decode().lower());fmts.append(f'S{b[i+16]}')
 if sum(int(x[1:]) for x in fmts)!=l:raise ValueError(f)
 return np.frombuffer(b,dtype=list(zip(names,fmts)),offset=h,count=n)
if __name__=='__main__':
 for yr in [1995,2004]:
  z=zipfile.ZipFile(f'raw/{yr}.zip');f=next(x for x in z.namelist() if x.endswith('dbf') and x.split('/')[1][:3].lower() in ['may','ene'])
  a=dbf(z,f)
  print(f,len(a),a.dtype.names[-25:])
  from collections import Counter
  for c in ['esc','e_civ','fac','c_res','ent','n_ent','h_mud','l_nac','sex']:
   if c in a.dtype.names: print(c,Counter(a[c]).most_common(12))
