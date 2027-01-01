from pathlib import Path
import cv2 as cv, numpy as np, itertools, hashlib,csv
cv.setNumThreads(1)
import subprocess
folder=Path(__file__).resolve().parent
source='https://www.frontiersin.org/files/Articles/1144650/fpls-14-1144650-HTML/image_m/fpls-14-1144650-g00'
sha={5:"7c75caa425f7109c33da11e20304bc7dbae3ccd453e59294c7ea25d710ac6689",7:"5daae4ff17a32e4a778b7b161642db8e614fa0522ac5d5a1a7d60b6f974d41f8"}
panels=[]
for f,xx,yy in [(5,[242,503,776,1018],[751,912]),(7,[330,530,730,930],[50,205])]:
 raw=subprocess.check_output(['curl','-fsSL','--max-time','60','--retry','2',source+str(f)+'.jpg'])
 assert hashlib.sha256(raw).hexdigest()==sha[f]
 im=cv.imdecode(np.frombuffer(raw,np.uint8),0)
 panels.extend([im[y:y+140,x:x+190] for y in yy for x in xx])
def score(a,b):return cv.minMaxLoc(cv.matchTemplate(b,a[12:-12,12:-12],cv.TM_CCOEFF_NORMED))[1]
def hp(a):
 a=a.astype(np.float32)
 return a-cv.GaussianBlur(a,(0,0),4)
records=[]
for i,j in itertools.combinations(range(16),2):
 a,b=panels[i],panels[j]
 group='5D' if j<8 else 'cross' if i<8 else 'hits' if (i,j) in [(10,11),(13,15)] else 'other7A'
 records.append((group,i,j,score(a,b),score(hp(a),hp(b))))
for group in ('5D','cross','other7A','hits'):
 r=[row for row in records if row[0]==group]
 print(group,len(r),np.median(np.array([row[3:] for row in r]),axis=0),max(r,key=lambda row:row[3]),max(r,key=lambda row:row[4]))
 if group=='hits':print(r)
with open(folder/'controls.csv','w',newline='') as f:
 w=csv.writer(f);w.writerow(('group','i','j','raw','detail'));w.writerows(records)

# Discard margins and bands near two vertical lines and one horizontal line.
def masked(a,b):
 a,b=hp(a),hp(b)
 def dist(p,marks):return np.min(abs(np.asarray(p)[:,None]-marks),axis=1)
 xx=np.arange(24,166);yy=np.arange(24,116)
 xx=xx[dist(xx,[65,132])>14];yy=yy[dist(yy,[74])>14]
 a=a[np.ix_(yy,xx)]
 def normalize(z):
  z=z-z.mean()
  return z/np.linalg.norm(z)
 a=normalize(a)
 return max(np.sum(a*normalize(b[np.ix_(yy+y,xx+x)])) for x in range(-6,7) for y in range(-6,7))
for g in ['5D','cross','other7A','hits']:
 print(g,sorted([(float(masked(panels[i],panels[j])),i,j) for group,i,j,_,_ in records if group==g],reverse=True)[:2])
