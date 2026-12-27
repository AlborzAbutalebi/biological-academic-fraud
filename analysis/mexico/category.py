import subprocess,pandas as pd, numpy as np
r=pd.read_csv('04b/robustness.csv')
pub=pd.read_csv('04b/sex.csv')
records=[]
for name,folder in [('1995','census'),('2000','census/y2000'),('ENE','ene'),('ENEU','eneu'),('ENOE','enoe')]:
 if name.isdigit():
  d=pd.read_csv(folder+'/models.csv')
  d=d[d.sex==1].replace({'outcome':{'6-8':'six8','0-8':'zero8'},'scenario':{'main':'A3'}}).rename(columns={'scenario':'table'})
 else:
  d=pd.read_csv(folder+'/estimates.csv')
  d=d[(d.sex==1)&(d.spec=='base')].copy()
  src="""import model,pandas as pd
y=pd.read_pickle('raw/panel.pkl') if __import__('pathlib').Path.cwd().name=='eneu' else model.panel()
y=y[y.ent==y.l_nac_c]
rows=[]
for t in ['A10','A11']:
 rows.extend(model.fit(y,1,'base',t))
pd.DataFrame(rows).to_csv('nonmovers.csv',index=False)
"""
  subprocess.run(['python3','-c',src],cwd=folder,check=True)
  q=pd.read_csv(folder+'/nonmovers.csv');q.table+='_home'
  d=pd.concat([d,q])
 for t in ['A3','A6','A8','A9','A10','A11']:
  row=d[d.table==(t+'_home' if t in ['A10','A11'] else t)].set_index('outcome')
  v=float(pub[(pub.dataset==name)&(pub.outcome=='0-8')].men.iloc[0] if t=='A3' else r[(r.dataset==name)&(r.table==t)].D.iloc[0])
  s,z=row.loc['six8','beta'],row.loc['zero8','beta']
  records.append([name,t,int(row.loc['years','n']),v,s,z,abs(s-v)<abs(z-v),row.loc['years','beta']])
o=pd.DataFrame(records,columns='dataset table n published six8 zero8 nearer6to8 years'.split())
o.to_csv('category.csv',index=False)
print(o.round(6).to_string(index=False))
