"""python3 audit.py [cache-dir]. Needs curl, numpy, scipy and opencv-python-headless."""
from pathlib import Path
from itertools import combinations
import hashlib, subprocess, sys, csv
import numpy as np
import cv2 as cv
from scipy.stats import studentized_range, f
out = Path(__file__).resolve().parent
cache = Path(sys.argv[1]) if len(sys.argv)>1 else Path('/tmp/bone')
cache.mkdir(parents=True,exist_ok=True)
figs={}
for line in (out/'sha256.txt').read_text().splitlines():
    sha,name=line.split()
    target=cache/name
    if not target.exists():
        url='https://pmc-oa-opendata.s3.amazonaws.com/PMC10972765.1/'+('mmc1.docx' if name=='sup.docx' else name)
        subprocess.run(['curl','--retry','2','-fsSL',url,'-o',str(target)],check=True)
    if hashlib.sha256(target.read_bytes()).hexdigest()!=sha:raise ValueError(name)
    if name.endswith('jpg'):figs[int(name[2])]=cv.imread(str(target))

# Top-left pixel coordinates, width, height. Avoid edges and lower-right scale bars.
groups=['Control','GL','GLU','C+M/GLU','C@M/GLU']
sections={}
def add(section,rows,cols,xs,ys,w,h):
    result={}
    for y,r in zip(ys,rows,strict=True):
        for x,c in zip(xs,cols,strict=True):
            result[f'{r} {c}']=figs[int(section[0])][y:y+h,x:x+w]
    sections[section]=result
add('3A',[1,3,5],groups[1:3]+groups[-1:],[41,161,282],[25,118,212],105,65)
add('3C',[7,14],groups[:3]+groups[-1:],[44,131,218,306],[400,531],78,50)
add('4F',['RUNX2','ALP','OCN','OPN','Col1a','GAPDH'],['blot'],[109],[547,592,634,678,725,781],208,29)
add('5B',groups[3:],[0,3,7,14],[19,141,263,385],[233,323],110,75)
add('5F',groups,[0,2,4,5],[19,111,204,296],[658,722,786,850,914],84,56)
add('6B',['5w','10w'],groups,[56,203,351,498,646],[208,467],128,128)
add('6Bcor',['5w','10w'],groups,[56,203,351,498,646],[352,613],128,66)
add('7A',['HE','Masson'],groups,[51,201,351,501,652],[37,169],129,45)
add('7Azoom',['HE','Masson'],groups,[51,201,351,501,652],[94,227],129,45)
add('5D_7B',groups[-2:],[0,3,7,14],[19,146,273,400],[463,533],116,51)
for r,y in zip(['OCN','OPN'],[335,401]):
    for c,x in zip(groups,[43,193,344,495,646]):
        sections['5D_7B'][r+' '+c]=figs[7][y:y+51,x:x+116]

def gray(a): return cv.cvtColor(a,cv.COLOR_BGR2GRAY).astype(np.float32)
def score(a,b):
    # Relative orientation, translation and texture comparison.
    h,w=a.shape
    my,mx=h//6,w//6
    core=a[my:h-my,mx:w-mx]
    best=(-2,)
    for i in range(4):
        y=np.rot90(b,i)
        for flip in (False,True):
            t=np.fliplr(y) if flip else y
            if any(i<j for i,j in zip(t.shape,core.shape)):continue
            _,r,_,(x0,y0)=cv.minMaxLoc(cv.matchTemplate(t,core,cv.TM_CCOEFF_NORMED))
            if r>best[0]:
                crop=t[y0:y0+core.shape[0],x0:x0+core.shape[1]]
                def hp(k): return (k-cv.GaussianBlur(k,(0,0),2)).flatten()
                hp_r=np.corrcoef(hp(core),hp(crop))[0,1]
                best=(r,hp_r,i*90,flip,x0-mx,y0-my)
    return best

with (out/'matches.csv').open('w',newline='') as fh:
    writer=csv.writer(fh)
    writer.writerow(['section','a','b','gray_r','highpass_r','ccw_deg','horizontal_flip_after_rotation','dx','dy'])
    for section,panels in sections.items():
        scores=[]
        for a,b in combinations(panels,2):
            best=score(gray(panels[a]),gray(panels[b]))
            scores.append((best,a,b))
            writer.writerow([section,a,b,*best])
        print(section,len(scores),sorted(scores,reverse=True)[0])
# Sensitivity test. Simulate a flipped, translated, contrast-changed, JPEG reencoded field in memory.
x=sections['3C']['7 Control']
z=np.roll(np.fliplr(x),(2,4),(0,1))
z=cv.imdecode(cv.imencode('.jpg',cv.convertScaleAbs(z,alpha=.85,beta=5),[cv.IMWRITE_JPEG_QUALITY,85])[1],1)
print('Synthetic control',score(gray(x),gray(z)))

# Figure 6. Coordinates manually read and verified against dark-pixel runs of SD caps.
# Same scale within each chart, so standardised tests can use pixel units.
with (out/'tukey.csv').open('w',newline='') as fh:
    w=csv.writer(fh)
    w.writerow(['endpoint','group_1','group_2','mean_1','mean_2','sd_1','sd_2','p_tukey','p_min_2px','p_max_2px'])
    for endpoint,base,unit,coords in [
        ('BV/TV',982,50/263,[(884.5,918.5),(859.5,926),(869.5,894.5),(836,896.5),(778,825.5)]),
        ('BMD',986.5,.6/263.5,[(903.5,934),(883.5,941.5),(899,913.5),(871.5,898.5),(826,860)])]:
        mu=base-np.mean(coords,1)
        sd=np.diff(coords,axis=1).ravel()/2
        def se(s):return np.sqrt(np.mean(s**2)/3)
        F=np.var(mu,ddof=1)/se(sd)**2
        print(endpoint,F,f.sf(F,4,10))
        for i,j in combinations(range(5),2):
            delta=abs(mu[i]-mu[j])
            def prob(x):return float(studentized_range.sf(x,5,10))
            bounds=[prob(delta/se(sd)),prob((delta+4)/se(sd-2)),prob(max(0,delta-4)/se(sd+2))]
            w.writerow([endpoint,groups[i],groups[j],*(unit*np.array([mu[i],mu[j],sd[i],sd[j]])),*bounds])
# Approximate blot densitometry from four lane rectangles, contrast integral relative to background.
bounds=[109,161,211,261,317]
with (out/'bands.csv').open('w',newline='') as fh:
    w=csv.writer(fh)
    w.writerow(['marker','background_percentile','Control','GL','GLU','C@M/GLU'])
    for perc in [70,85,95]:
        bands=[]
        for y in [547,592,634,678,725,781]:
            row=gray(figs[4][y:y+29])
            vals=[]
            for x1,x2 in zip(bounds,bounds[1:]):
                roi=row[:,x1:x2]
                vals.append(np.maximum(np.percentile(roi,perc)-roi,0).sum())
            bands.append(vals)
        ratio=np.array(bands[:-1])/bands[-1]
        for marker,values in zip(['RUNX2','ALP','OCN','OPN','Col1a'],ratio/ratio[:,0,None]):
            w.writerow([marker,perc,*values])

# Figure 5C red C+M/GLU series, ordinate ticks 0 at y372 and 300 at y216.
for day,x,lo,hi in [(3,666,298,306),(7,720,290,312),(14,773,305,322)]:
    b,g,r=figs[5][lo:hi,x-2:x+3].astype(float).transpose(2,0,1)
    ink=np.maximum(r-np.maximum(g,b)-45,0)
    center=np.average(np.arange(lo,hi),weights=ink.sum(1))
    print('5C C+M/GLU day',day,'red marker y',round(center,2),'intensity',round((372-center)*300/156,2))
