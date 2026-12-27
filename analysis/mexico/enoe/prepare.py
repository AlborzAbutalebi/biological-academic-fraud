from pathlib import Path
import pandas as pd, numpy as np,zipfile, time
cols='r_def ent con v_sel n_hog h_mud n_ent n_ren c_res sex eda nac_anio l_nac_c e_con t_loc fac anios_esc cd_a upm'.split()
for p in sorted(Path('raw').glob('*.zip')):
 out=p.with_suffix('.npz')
 if out.exists() or not zipfile.is_zipfile(p):continue
 z=zipfile.ZipFile(p)
 f=next(x for x in z.namelist() if 'sdem' in x.lower() and x.lower().endswith('csv'))
 d=pd.read_csv(z.open(f),encoding='latin1',usecols=lambda x:x.lower() in cols,dtype=str,keep_default_na=False)
 d.columns=d.columns.str.lower()
 d=d[cols].apply(pd.to_numeric,errors='coerce').fillna(-1).astype('int32')
 rows=len(d)
 d=d[(d.r_def==0)&d.c_res.isin([1,3])&(d.eda.between(16,68))]
 np.savez(out,**{k:d[k].values for k in cols},total=rows)
 print(p,rows,len(d),d.l_nac_c.between(1,32).mean(),d.anios_esc.mean(),d['n_ent'].value_counts().to_dict(),flush=True)
