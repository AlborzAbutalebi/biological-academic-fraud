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
acquire("article.pdf", "https://paulbuerkner.com/publications/pdf/2017__Arslan_et_al__Proceedings_B.pdf", "e06a4c4bfe93a7116cc3d00d6d3805972a8d12057f18c2c7fbe4b905c901a939")
acquire("appendix.pdf", "https://ndownloader.figshare.com/files/9104860", "ecb755883f8135dc178d81e085ed77ba2b54dcbd9338fa5ec290da449dfcf160")

import re,csv,pymupdf
root=here
src=source
s = subprocess.check_output(['pdftotext','-layout',str(src/'appendix.pdf'),'-']).decode()
txt=s.split('6.1    Table')[-1].split('6.2     Model descriptions')[0]
matches=re.findall(r"(20th-century Sweden|Historical Sweden|Krummhörn|Québec)\s+([mr]\d+)\s+(.+?)\s+(-?\d+\.\d+)\s*\[\s*(-?\d+\.\d+);\s*(-?\d+\.\d+)\]",txt)
assert len(matches)==len([x for x in txt.splitlines() if '[' in x])==96
assert all(float(m[4])<=float(m[3])<=float(m[5]) for m in matches)
print('96 interval checks passed')
with open(src/'table_checks.csv','w',newline='') as f:
 w=csv.writer(f)
 w.writerow(['Population','Model','Estimate','95% lower','95% upper'])
 for p,m,_,e,l,u in matches: w.writerow([p,m,e,l,u])
ids={'20th-century Sweden':'swed','Historical Sweden':'ddb','Krummhörn':'krmh','Québec':'rpqa'}
# Independent PDF geometric extraction from grid coordinates in Figure 3, p. 6
pdf=pymupdf.open(src/'article.pdf')
drawings=pdf[5].get_drawings()
rows=list(csv.reader((src/'table_checks.csv').open()))[1:]
assert len(rows)==96
figout=[]; fixed=[];modern={}
for pos,(pop,c) in enumerate(ids.items()):
 # Grid labels read from the original axes. Tick spacing uses minor grids.
 tick,step=[(-8,1),(-30,5),(-40,10),(-12.5,2.5)][pos]
 region=[z for z in drawings if (z['rect'].x0>300)==(pos%2==1) and (z['rect'].y0>200)==(pos>1) and z['rect'].y0<334]
 grid=sorted(z['rect'].x0 for z in region if z['rect'].height>120 and z['rect'].width==0 and z['color'] and z['color'][0]>.8)
 markers=sorted(z['rect'].x0 for z in region if z['rect'].height>120 and z['rect'].width==0 and z['color'] and z['color'][0]<.5)
 bars=sorted([z['rect'] for z in region if z['rect'].height==0 and z['rect'].width>2 and z['color'] and z['color'][0]<.5],key=lambda b:(-b.y0,b.x0))
 assert len(markers)==2
 unit=(grid[-1]-grid[0])/(len(grid)-1)/step
 def value(x):return tick+(x-grid[0])/unit
 assert abs(value(markers[1]))<.002
 sample=[r for r in rows if r[0]==pop]
 assert len(sample)==len(bars)
 # Figure order matches the appendix, except two Krummhörn r18 rows share y.
 for j,((_,m,e,l,u),bar) in enumerate(zip(sample,bars)):
  l2,u2=value(bar.x0),value(bar.x1)
  figout.append([pop,m,e,l,u,round(l2,5),round(u2,5),round(max(abs(float(l)-l2),abs(float(u)-u2)),5)])
  if c=='swed':modern[m]=tuple(map(float,(e,l,u)))
  if not j:
   print(pop,'m3 from vector marker',round(value(markers[0]),4))
   assert abs(value(markers[0])-float(e))<.005
 print('rows, negatives, intervals < 0',len(sample),sum(float(r[2])<0 for r in sample),sum(float(r[4])<0 for r in sample))

assert max(r[-1] for r in figout)<.001
with open(root/'comparison.csv','w',newline='') as f:
 w=csv.writer(f);w.writerow('population model estimate low high figure_low figure_high max_error'.split());w.writerows(figout)
rev=['bf26fc4e6bb32a0bd256efd6315762a5b19cd109','509e365d1cd4dd6cf4e077799d8915bf36a053a1']
for k,v in enumerate(rev):
 def block(n):
  url='https://raw.githubusercontent.com/rubenarslan/paternal_age_fitness/'+v+'/'+n+'.html'
  s=subprocess.check_output(['curl','-fsSL','--max-time','60',url]).decode()
  return s.split('id="m3_children_linear"')[1].split('id="m4')[0]
 main=block('2_swed_main_models');comp=block('2_compare_main_models')
 trip=tuple(map(float,re.search(r'20th-century Sweden\s+(-[\d.]+)\s+\[\s*(-[\d.]+);\s*(-[\d.]+)\]',comp).groups()))
 formula=re.search('## Formula: (.*)',main)[1].strip()
 print(v,trip,re.search(r'Family: (.*)',main)[1],re.search(r'Number of observations: (\d+)',main)[1],re.search(r'Number of levels: (\d+)',main)[1])
 if k==0:old=trip;assert [round(x,1) for x in trip]==[-3.4,-5.9,-.9]
 else:assert trip==modern['m3']
new=modern['m3']
print('old→new difference, proportional magnitude increase, width reduction',new[0]-old[0],new[0]/old[0]-1,1-(new[2]-new[1])/(old[2]-old[1]))
