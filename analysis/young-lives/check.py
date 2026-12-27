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
acquire("article.xml", "https://pmc-oa-opendata.s3.amazonaws.com/PMC6620502.1/PMC6620502.1.xml", "d9ed5195eb5e405a73627f9e87b97df6ac554d667d5ed9177c92c4e976aa600a")
acquire("mmc1.docx", "https://pmc-oa-opendata.s3.amazonaws.com/PMC6620502.1/mmc1.docx", "9b21200c0c4a490abbae7c73fac2fd23cde99376a33f20e7092c0645a71a6186")
from xml.etree import ElementTree as ET
from zipfile import ZipFile
from collections import defaultdict
import csv, math
here=Path(__file__).resolve().parent

main=ET.parse(source/'article.xml')
supp=ET.fromstring(ZipFile(source/'mmc1.docx').read('word/document.xml'))
tables={'M4':[[''.join(c.itertext()).replace('−','-') for c in r] for r in main.findall('.//table-wrap')[3].findall('.//tr')]}
for i,t in enumerate(supp.findall('.//{*}tbl'),1):
 if i<4:continue
 tables[f'S{i}']=[[''.join(a.text or '' for a in c.findall('.//{*}t')) for c in r.findall('./{*}tc')] for r in t.findall('./{*}tr')]
countries=['Ethiopia','India','Vietnam']
specs=['base','health','logit','3nn','age9','BCG','polio']
cols={x:list(zip(countries,[s]*3)) for x,s in [('M4','base'),('S4','health'),('S8','age9')]}
for j,c in enumerate(countries): cols['S'+str(j+5)]=[(c,'logit'),(c,'3nn')]
cols['S9']=[('Ethiopia','BCG'),('India','BCG'),('India','polio'),('Vietnam','BCG')]
labels=['Height','BMI','Weight','PPVT','Mathematics','Global','Whether child can read','Whether child can write','Highest','Language','English']
aliases=['HAZ','BMIZ','WAZ','PPVT','math','EGRA','read','write','grade','language','English']
def domain(y):return ('growth' if y in aliases[:3] else 'school' if y=='grade' else 'test')
d=defaultdict(dict)
for table,t in tables.items():
 yr=None
 for row in t[2:]:
  if not row[0].strip():continue
  if 'survey' in row[0]:
   yr=int(row[0][:4]);continue
  assert yr and len(row)==1+2*len(cols[table])
  y=next(aliases[i] for i,label in enumerate(labels) if row[0].startswith(label))
  for (country,spec),beta,p in zip(cols[table],row[1::2],row[2::2]):
   if p in ('–','--'):continue
   assert len(p.split('.')[1])==2 and spec not in d[country,yr,y]
   d[country,yr,y][spec]=(table,float(beta),float(p))
assert len(d)==46 and all(set(z)==set(specs[:6+(c=='India')]) for (c,_,_),z in d.items())
def save(name,rows):
 with (here/(name+'.csv')).open('w',newline='') as f:
  w=csv.writer(f);w.writerows(rows)
def key(k):return [*k,domain(k[2])]
base=['country','year','outcome','family']

for k in [('India',2009,'read'),('Ethiopia',2013,'language'),('Ethiopia',2013,'math'),('India',2009,'HAZ')]:
 print(k,d[k])
print('Positive grade estimates',sum(b>0 for k,z in d.items() if k[2]=='grade' for _,b,_ in z.values()))
assert d['India',2009,'read']['health'][1:]==(.01,.69)
assert all(k not in d for k in [('Ethiopia',2013,'read'),('Ethiopia',2013,'write')])
a=[base+['min_ATT','max_ATT','n_positive','n_p_lt_05','n_p_eq_05','max_p','models_at_max_p']]
for k,z in d.items():
 beta=[z[s][1] for s in specs[:5]];ps=[z[s][2] for s in specs[:5]]
 a.append(key(k)+[min(beta),max(beta),sum(b>0 for b in beta),sum(p<.05 for p in ps),ps.count(.05),max(ps),','.join(s for s,p in zip(specs,ps) if p==max(ps))])
save('five_models',a)
rr=[['model','family','n','positive','negative','p<.05','p=.05','p<.05 among primary p<.05','p<.05 among primary p>.05','flipped sign vs base']]
def scope(f,k):return f=='total' or f==domain(k[2])
for s in specs:
 for f in ('growth','test','school','total'):
  q=[(z[s][1],z[s][2],z['base'][1],z['base'][2]) for k,z in d.items() if s in z and scope(f,k)]
  rr.append([s,f,len(q),*[sum(t) for t in zip(*[(b>0,b<0,p<.05,p==.05,p<.05 and p0<.05,p<.05 and p0>.05,b*b0<0) for b,p,b0,p0 in q])]])
save('summary',rr)
for row in rr:print(*row)
for m in (3,4,5,6):
 ss=['base','logit','3nn','health','age9','BCG'][:m]
 print(ss)
 for f in ('growth','test','school','total'):
  keys=[k for k in d if scope(f,k)]
  n=lambda lim:[k for k in keys if all(d[k][s][2]<=lim for s in ss)]
  print(f,len(keys),sum(all(d[k][s][1]>0 for s in ss) for k in keys),len(n(.04)),len(n(.05)),n(.04) if f=='total' else '')
# Upper bounds transcribed from Results text, exclusive. Each base entry printed p at most .05 has a matching prose claim.
limits={
'Ethiopia':{2009:{'PPVT':.001,'math':.05,'EGRA':.05,'read':.01,'write':.01,'grade':.01},2013:{'grade':.01}},
'India':{2009:{'HAZ':.05,'EGRA':.01,'write':.05,'grade':.001},2013:{'English':.05,'PPVT':.001,'grade':.01}},
'Vietnam':{2009:{'BMIZ':.05,'WAZ':.05,'PPVT':.01,'math':.01,'EGRA':.05,'write':.05,'grade':.001},2013:{'BMIZ':.05,'PPVT':.05,'grade':.01}}}
p0={k:z['base'][2] for k,z in d.items()}
caps={k:limits[k[0]][k[1]].get(k[2],1) for k in d}
assert all((p0[k]<=.05)==(caps[k]<=.05) for k in d)
def sel(p,method):
 n=len(p);order=sorted(p,key=p.get)
 if method=='raw':return {k for k in p if p[k]<.05}
 if method=='bonf':return {k for k in p if p[k]<=.05/n}
 if method=='holm':
  j=next((j for j,k in enumerate(order) if p[k]>.05/(n-j)),n)
  return set(order[:j])
 assert method in ('BH','BY')
 h=1 if method=='BH' else sum(1/i for i in range(1,n+1))
 return set(order[:max([0]+[j for j,k in enumerate(order,1) if p[k]<=.05*j/(n*h)])])
res=[['inputs','family','method','n','minimum_rejections','maximum_rejections','always','ambiguous']]
for inputs in ('table','table+text'):
 for family in ('total','growth','test','school'):
  keys=[k for k in d if scope(family,k)]
  lo={k:max(1e-12,round(p0[k]-.005,3)) for k in keys}
  hi={k:min(1,round(p0[k]+.005,3),caps[k] if inputs=='table+text' else 1)-1e-12 for k in keys}
  assert all(hi[k]>lo[k] for k in keys)
  for method in ('raw','bonf','holm','BH','BY'):
   always=sel(hi,method);possible=sel(lo,method)
   assert always<=possible
   names=lambda x:' | '.join(' '.join(map(str,k)) for k in sorted(x))
   res.append([inputs,family,method,len(keys),len(always),len(possible),names(always),names(possible-always)])
   print(*res[-1][:6])
save('multiplicity',res)
# Intersection-union sensitivity tests. The maximum p-value is valid under 
# the null that at least one tested model has a zero effect, if each component 
# p-value is valid. This does not turn different estimands into one effect.
r=[['specifications','family','n','minimum_Holm','maximum_Holm','always','ambiguous']]
for m in (1,3,4,5,6):
 ss=['base','logit','3nn','health','age9','BCG'][:m]
 for family in ('total','growth','test','school'):
  p={k:max(z[s][2] for s in ss) for k,z in d.items() if scope(family,k)}
  lo={k:max(1e-12,round(v-.005,3)) for k,v in p.items()}
  hi={k:min(1,round(v+.005,3))-1e-12 for k,v in p.items()}
  A=sel(hi,'holm');B=sel(lo,'holm');assert A<=B
  r.append(['+'.join(ss),family,len(p),len(A),len(B),names(A),names(B-A)])
save('conjunction',r)
