"""Figure 7 of Li et al. 2023. Requires NumPy, OpenCV, SciPy and curl."""
import csv
import hashlib
from itertools import combinations, combinations_with_replacement
from pathlib import Path
import re
import subprocess
from xml.etree import ElementTree as ET

import numpy as np
import cv2
from scipy.stats import f, studentized_range

cv2.setNumThreads(1)
base = Path(__file__).resolve().parent
pmc = 'https://pmc-oa-opendata.s3.amazonaws.com/PMC10017854.1/'
front = 'https://www.frontiersin.org/files/Articles/1144650/fpls-14-1144650-HTML/image_m/'
jpg = 'fpls-14-1144650-g007.jpg'

def fetch(url,digest):
    raw = subprocess.check_output(['curl','-fsSL','--max-time','60','--retry','2',url])
    if hashlib.sha256(raw).hexdigest() != digest:
        raise ValueError('Source changed at '+url)
    return raw

def picture(url,digest):
    return cv2.imdecode(np.frombuffer(fetch(url,digest),np.uint8),cv2.IMREAD_GRAYSCALE)

def save(filename,rows):
    with (base/filename).open('w',newline='') as file:
        w=csv.DictWriter(file,fieldnames=rows[0].keys())
        w.writeheader()
        w.writerows(rows)

lines=['WT','L24','L29','L36']
names=[tr+' '+g for tr in ['control','mannitol'] for g in lines]
paper = picture(front+jpg,'5daae4ff17a32e4a778b7b161642db8e614fa0522ac5d5a1a7d60b6f974d41f8')
archive = picture(pmc+jpg,'44fbb2dccb9430c842a9d29aa1fb3e89d62befc4caffce6273d1a67ee8095f32')
assert paper.shape==(785,1414) and archive.shape==(393,707)
pairs=[]
for label,im in [('Frontiers',paper),('PMC',cv2.resize(archive,(1414,785)))]:
    panels=[im[y:y+140,x:x+190] for y in [50,205] for x in [330,530,730,930]]
    hits=[]
    for i,j in combinations(range(8),2):
        a,b = panels[i],panels[j]
        core=a[12:-12,12:-12]
        _,peak,_,(x,y)=cv2.minMaxLoc(cv2.matchTemplate(b,core,cv2.TM_CCOEFF_NORMED))
        row=dict(source=label,first=names[i],second=names[j],dx=x-12,dy=y-12,
                 peak=round(peak,6),registered_r='',min_patch_r='',affine='')
        if peak>.50:
            warp = np.float32([[1,0,x-12],[0,1,y-12]])
            _,warp=cv2.findTransformECC(a,b,warp,cv2.MOTION_AFFINE,
                (cv2.TERM_CRITERIA_COUNT|cv2.TERM_CRITERIA_EPS,120,1e-6))
            comp=cv2.warpAffine(b,warp,(190,140),flags=cv2.WARP_INVERSE_MAP|cv2.INTER_LINEAR)[12:-12,12:-12]
            def corr(a,b):
                return round(np.corrcoef(a.ravel(),b.ravel())[0,1],6)
            row['registered_r']=corr(core,comp)
            row['min_patch_r']=min(corr(core[v:v+25,u:u+25],comp[v:v+25,u:u+25])
                                     for u in range(0,150,25) for v in range(0,100,25))
            row['affine']=' '.join(f'{z:.7f}' for z in warp.ravel())
            hits.append((i,j))
            print(row)
        pairs.append(row)
    print(label,'next highest',sorted([r['peak'] for r in pairs if r['source']==label])[-3])
    assert hits==[(2,3),(5,7)]
save('comparisons.csv',pairs)

xml=ET.fromstring(fetch(pmc+'PMC10017854.1.xml','03ba9f2cfaf5371567c04fcaa10242015f7bbb1403fe13ed50ecbef643413a24'))
paragraph=next(''.join(p.itertext()) for p in xml.findall('.//p') if '20.83%' in ''.join(p.itertext()))
assert 'three experiments with 36 plants' in ''.join(xml.find('.//fig[@id="f7"]').itertext())
percs=np.array(re.findall(r'([0-9]+\.[0-9]+)%',paragraph),float)
assert np.array_equal(percs,[20.83,45.14,42.36,46.53])
def match(n):
    return abs(np.rint(n*percs/100)*100/n-percs)<.005
for n in (27,108,144):
    print(n,'nearest attainable percentages',np.rint(n*percs/100)*100/n)
print('Smallest common denominator',next(n for n in range(1,501) if match(n).all()))
print('Individual minimum denominators',[next(n for n in range(1,501) if match(n)[i]) for i in range(4)])
# Measure center-line extents excluding the horizontal axis and letters.
sd=[]
for x in (981,1104,1227,1350):
    y=np.where(paper[430:730,x]<60)[0]+430
    seg=max(np.split(y,np.flatnonzero(np.diff(y)>1)+1),key=len)
    sd.append(round((seg[-1]-seg[0]-2)/10,1))
print('Half-widths in percentage points',sd)
rows=[]
for n,m in [(3,48),(4,36)]:
    for k,rate in enumerate(percs):
        s=round(rate*n*m/100)
        a=np.array([v for v in combinations_with_replacement(range(m+1),n) if sum(v)==s])
        sample_sd=a.std(axis=1,ddof=1)*100/m
        for metric,z in [('SD',sample_sd),('SEM',sample_sd/np.sqrt(n))]:
            i=np.argmin(abs(z-sd[k]))
            rows.append(dict(line=lines[k],experiments=n,plants=m,rate=rate,metric=metric,
                             graphic=sd[k],nearest=round(z[i],5),example_counts=' '.join(map(str,a[i]))))
    for metric in ['SD','SEM']:
        # Summary-based one-way ANOVA and Duncan ranges, no imputed raw counts.
        MSE=np.mean(np.square(sd))*(n if metric=='SEM' else 1)
        df=4*(n-1)
        F=n*percs.var(ddof=1)/MSE
        print(n,metric,'F',F,'p',f.sf(F,3,df))
        for r in range(2,5):
            threshold=studentized_range.ppf(.95**(r-1),r,df)*np.sqrt(MSE/n)
            print('rank span',r,'critical gap',round(threshold,3))
            assert np.sort(percs)[r-1]-percs[0]>threshold>np.ptp(percs[1:])
save('bars.csv',rows)
