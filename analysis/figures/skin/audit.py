"""Image and chart audit of He et al. (2025). Dependencies in README."""
from pathlib import Path
import hashlib, csv, subprocess, itertools, math
import cv2 as cv
import numpy as np
import pymupdf

root=Path(__file__).resolve().parent
cache=Path('/tmp/skin')
cache.mkdir(exist_ok=True)
source=cache/'article.pdf'
if not source.exists():
    subprocess.run(['curl','--retry','2','-fsSL','https://pmc-oa-opendata.s3.amazonaws.com/PMC11914521.1/PMC11914521.1.pdf','-o',str(source)],check=True)
if hashlib.sha256(source.read_bytes()).hexdigest()!='943f91c864e33d8da8048d997feffb5fdf3b66a5ef78a094951b9b97de149b45':
    raise ValueError('Unexpected PDF version, verify coordinates')
doc=pymupdf.open(source)
def fig(x):
    return cv.imdecode(np.frombuffer(doc.extract_image(x)['image'],np.uint8),1)
ims={n:fig(x) for n,x in [(4,89),(7,101),(8,109),(9,118),(10,133),(11,149),(12,154)]}
groups=['Con','GA','CGA','EGA','CEGA']
def width(patch,threshold):
    b,g,r=patch.astype(float).transpose(2,0,1)
    n=(g-np.maximum(b,r)>threshold).sum(axis=0)
    px=np.where(n>n.max()*.3)[0]
    xs=np.split(px,np.where(np.diff(px)>5)[0]+1)
    assert len(xs)==2
    a,b=[np.average(x,weights=n[x]) for x in xs]
    return b-a
def bar(image,x,baseline,top):
    # Median of five vertical transects, avoiding central error bars.
    heights=[]
    for offset in [-14,-11,-8,9,12]:
        column=image[top:baseline,x+offset,:].astype(float)
        j=np.flatnonzero((column.max(axis=1)>130)&(column.min(axis=1)<222))
        heights.append((baseline-top-np.split(j,np.where(np.diff(j)>2)[0]+1)[-1][0])*100/(baseline-top))
    return np.median(heights)
out=[]
for p,ys,xs,base,top in [('B',(635,872),(858,927,996,1064,1133),2250,1883),('C',(1210,1478),(1473,1540,1608,1676,1743),2251,1891)]:
    for j,x in enumerate([110,459,805,1153,1500]):
        gaps=np.array([[width(ims[7][y:y+200,x:x+318],th) for y in ys] for th in [15,25,40]])
        a,b=gaps[1]
        calc=100*(1-gaps[:,1]/gaps[:,0])
        plotted=bar(ims[7],xs[j],base,top)
        row=[p,groups[j],*[round(v,2) for v in [a,b,calc[1],plotted,plotted-calc[1],calc.max()-calc.min(),100*(1-(b-4)/(a+4))]]]
        print(*row)
        out.append(row)
with (root/'migration.csv').open('w',newline='') as f:
    w=csv.writer(f)
    w.writerow('panel group gap_0 gap_12 closure_pct bar_pct bar_minus_closure_pp threshold_range_pp max_closure_2px'.split())
    w.writerows(out)

# Coordinates on PMC JPEG layout, converted to the full-size PDF images.
panels={}
def add(n,label,x,y,w,h):
    im=ims[n]
    sx=im.shape[1]/{4:764,7:764,8:764,9:765,10:765,11:750,12:765}[n]
    sy=im.shape[0]/{4:1104,7:977,8:1028,9:558,10:460,11:1134,12:613}[n]
    patch=im[round((y+2)*sy):round((y+h-2)*sy), round((x+2)*sx):round((x+w-2)*sx)]
    panels[f'{n}{label}']=patch
for k,g in enumerate(groups):
    for l,y in zip('CEG',[268,556,852]):
        for d in range(3):
            add(4,f'{l}_{g}_{d*2+1}',23+84*k,y+84*d,80,80)
    for l,y in [('A',23),('Aoverlay',120),('B0',261),('B12',359),('C0',500),('C12',611)]:
        add(7,l+'_'+g,45+144*k,y,138,92 if not l.startswith('C') else 105)
    for d in range(5):
        add(9,f'B_{g}_{[0,3,6,12,18][d]}',49+66*d,219+68*k,61,61)
    for idx,y in enumerate([22,94,169,241,314,387]):
        add(10,f'A_{g}_{idx}',27+114.5*k,y,112,70)
    for idx,y in enumerate([20,107,197,285,377,464,573,661,755,844]):
        add(11,f'ABC_{g}_{idx}',41+142.3*k,y,137,86)
    for idx,y in enumerate([23,92,172,242,321,391,471,540]):
        add(12,f'ACEG_{g}_{idx}',27+113.5*k,y,110,67)
for k,g in enumerate(['Con','Stim','GA','CGA','EGA','CEGA']):
    for idx,y in enumerate([25,145,265,548,668,788]):
        add(8,f'AB_{g}_{idx}',26+124*k,y,117,117)
if __name__=='__main__':
    cv.setNumThreads(2)

    cv.setRNGSeed(101)
    sift=cv.SIFT_create(nfeatures=170,contrastThreshold=.018)
    def describe(p):
        # Maximum channel carries the fluorophore even on blue-only images.
        g=p.max(axis=2)
        g=cv.createCLAHE(clipLimit=2,tileGridSize=(4,4)).apply(g)
        kp,desc=sift.detectAndCompute(g,None)
        return np.array([k.pt for k in kp]),desc
    def match(a,b):
        pt,d=a; qt,e=b
        if len(pt)<6 or len(qt)<6:return 0
        ms=[m for m,n in cv.BFMatcher().knnMatch(d,e,k=2) if m.distance < .75*n.distance]
        if len(ms)<6:return 0
        A=np.float32([pt[m.queryIdx] for m in ms]);B=np.float32([qt[m.trainIdx] for m in ms])
        M,mask=cv.estimateAffinePartial2D(A,B,ransacReprojThreshold=3)
        if M is None:return 0
        keep=mask.ravel().astype(bool)
        if len(np.unique(B[keep].round(),axis=0))<6:return 0
        return int(keep.sum())
    normal={name:describe(p) for name,p in panels.items()}
    mirror={name:describe(p[:,::-1]) for name,p in panels.items()}
    hits=[]
    for a,b in itertools.combinations(panels,2):
        for flip,desc in [(0,normal),(1,mirror)]:
            k=match(desc[a],normal[b])
            if k>=6:hits.append((k,a,b,flip))
    print(len(panels),math.comb(len(panels),2),sorted(hits,reverse=True))
    with (root/'matches.csv').open('w',newline='') as f:
        w=csv.writer(f); w.writerow(['inliers','panel_a','panel_b','reflected_a'])
        w.writerows(sorted(hits,reverse=True))
