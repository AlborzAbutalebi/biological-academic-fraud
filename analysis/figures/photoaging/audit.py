"""Li et al. IJN 2025. Python 3, curl, numpy, scipy, opencv-python-headless."""
import hashlib,itertools,csv,subprocess
import cv2 as cv
import numpy as np
from scipy.stats import studentized_range, f
from pathlib import Path
here=Path(__file__).resolve().parent
url='https://pmc-oa-opendata.s3.amazonaws.com/PMC12002076.1/IJN-20-4571-g000'
sha={1:'066ed5bc4cb9b6a67d83135162f4341a12708eebe05abc5496a84408e2dc3ddc',
     6:'a9316562a4acbef3721ea746abf208a699141042f3fa97f83280a051936032f0',
     7:'f85b210038ee04aa8e5adf235f017bd40314ad386f3a209786f653f0c9deb099'}
def load(i):
    b=subprocess.check_output(['curl','-fsSL','--retry','2','--max-time','60',url+str(i)+'.jpg'])
    assert hashlib.sha256(b).hexdigest()==sha[i]
    return cv.imdecode(np.frombuffer(b,np.uint8),1)
imgs={i:load(i) for i in sha}
# Top left panel corners, equal interior crops, discard bottom scale-bar region.
fields={}
for fig,xs,ys in [(1,[34,222,411,600],[180,308,762,892,1021]),
                  (6,[22,205,388,571],[245,369,517,642,765])]:
    for j,x in enumerate(xs,1):
        for kind,y in zip(['HE','Masson','DAPI','DHE','merge'],ys):
            a=imgs[fig][y+4:y+99,x+4:x+172]
            if kind=='merge':
                for channel,idx in [('DAPI',0),('DHE',2)]:
                    fields[channel,fig,j,True]=a[:,:,idx]
            else:
                fields[kind,fig,j,False]=a[:,:,0] if kind=='DAPI' else a[:,:,2] if kind=='DHE' else cv.cvtColor(a,cv.COLOR_BGR2GRAY)
def score(a,b):
    # Search translation +/-16 x and +/-10 y plus reflection or half turn.
    return max((float(cv.matchTemplate(z,a[10:-10,16:-16],cv.TM_CCOEFF_NORMED).max()),tag)
               for z,tag in [(b,'same'),(b[::-1],'v'),(b[:,::-1],'h'),(b[::-1,::-1],'180')])
rows=[]
for k in ['HE','Masson','DAPI','DHE']:
    cases=[key for key in fields if key[0]==k and not key[3]]
    for a,b in itertools.combinations(cases,2):
        rows.append([k,*a[1:3],*b[1:3],'between',*score(fields[a],fields[b])])
    if k in ['DAPI','DHE']:
        for a in cases:
            rows.append([k,*a[1:3],*a[1:3],'merge',*score(fields[a],fields[(*a[:3],True)])])
with (here/'fields.csv').open('w',newline='') as out:
    w=csv.writer(out)
    w.writerow('kind figA columnA figB columnB comparison r transform'.split())
    w.writerows(rows)
for g in ['between','merge']:
    a=sorted([r for r in rows if r[5]==g],key=lambda r:r[-2])
    print(g,len(a),a[0],a[-1])
# Manually digitized y coordinates on PMC JPEGs. SD = bar top minus error cap.
# Ordered comparisons are reference, test, number of significance symbols.
axes={
'1C':(649,457,200,[499,567,604,640],[473,551,594,636],[3,3,3]),
'1D':(646,451,16,[605,570,530,494],[591,559,509,474],[1,3,3]),
'1E':(646,446,250,[512,552,584,618],[484,533,570,613],[2,3,3]),
'7A':(238,16,200,[230,139,209,76],[227,122,202,51],[3,0,3,3]),
'7B':(233,11,20,[83,152,123,187],[57,139,102,173],[3,0,3,1]),
'7C':(629,407,300,[603,522,559,479],[594,498,540,442],[3,0,3,1])}
out=[]
for name,(base,top,scale,bars,caps,stars) in axes.items():
    a=np.array(bars)
    sd=a-np.array(caps)
    ms=np.mean(sd**2)
    p=f.sf(6*np.var(a,ddof=1)/ms,3,20)
    print(name,'omnibus',p,'means',np.round((base-a)*scale/(base-top),2))
    for (i,j),s in zip([(0,1),(0,2),(0,3),(1,3)],stars):
        delta=abs(a[i]-a[j])
        def tukey(d,e):
            return studentized_range.sf(d/np.sqrt(np.mean(e**2)/6),4,20)
        # conservative independent +/-1 pixel uncertainty at every top/cap
        ps=[tukey(delta,sd),tukey(delta+2,sd-2),tukey(delta-2,sd+2)]
        out.append([name,i+1,j+1,s,p,*ps])
        print(i+1,j+1,s,*['%.3g'%v for v in ps])
with (here/'tests.csv').open('w',newline='') as fp:
    w=csv.writer(fp)
    w.writerow('panel ref compared symbols omnibus_p tukey_p lower_p upper_p'.split())
    w.writerows(out)
