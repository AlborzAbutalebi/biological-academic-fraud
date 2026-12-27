from pathlib import Path
import hashlib, subprocess
here=Path(__file__).resolve().parent
source=here/'inputs'
source.mkdir(exist_ok=True)
def acquire(name,url,sha):
    f=source/name
    if not f.exists():
        data=subprocess.check_output(['curl','--max-time','120','--retry','2','-fsSL',url])
        if hashlib.sha256(data).hexdigest()!=sha:raise ValueError('Unexpected bytes at '+url)
        f.write_bytes(data)
    if hashlib.sha256(f.read_bytes()).hexdigest()!=sha:raise ValueError('Check your copy of '+name)
acquire("supplement.pdf", "https://ars.els-cdn.com/content/image/1-s2.0-S0167629625000086-mmc1.pdf", "631d6fe91163bf77c19964bee9f54d5c59e8bc39d07015d9e893564ec22ac7b7")

import csv,re
sup=subprocess.check_output(['pdftotext','-layout',str(source/'supplement.pdf'),'-'],text=True).split(chr(12))
ds=['1995','2000','ENE','ENEU','ENOE']
def parse(pages,t):
    p=next(p for p in pages if p.strip().startswith('Table '+str(t)+':'))
    lines=p.splitlines()
    def vals(s):
        v=list(map(float,re.findall(r'-?\d+\.\d+',s)))
        assert len(v)==(4 if pages is sup and t=='A5' else 5),(s,v)
        return v
    pairs=[(vals(l),vals(lines[i+1])) for i,l in enumerate(lines) if l.strip().startswith(('Measles Rate*','Meas.Rate*'))]
    means=[vals(l) for l in lines if l.strip().startswith('Mean')]
    return [p[0] for p in pairs],[p[1] for p in pairs],means

q=list(csv.DictReader(open(here/'category.csv')))
A3=parse(sup,'A3')[0]
r=list(csv.DictReader(open(here/'comparison.csv')))
for i,name in enumerate(ds):
 for j,sex in enumerate(['men','women']):
  row=next(u for u in r if u['dataset']==name and u['sex']==sex)
  assert abs(float(row['b_paper'])-sum(A3[k][i] for k in range(4,5+j)))<1e-8
for t in ['A3','A6','A8','A9','A10','A11']:
 b,_se,_means=parse(sup,t)
 z=b[6::2] if t=='A3' else b[3:6]
 for i,name in enumerate(ds):
  row=next(u for u in q if u['dataset']==name and u['table']==t)
  assert float(row['published'])==z[0][i]
  if t!='A3':assert sum(v[i] for v in z)>.000015
 print(t,[round(sum(v),6) for v in zip(*z)])
