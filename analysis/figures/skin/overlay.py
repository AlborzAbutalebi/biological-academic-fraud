import cv2 as cv,numpy as np,itertools
from pathlib import Path
import pymupdf,hashlib
pdf=Path('/tmp/skin/article.pdf')
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='943f91c864e33d8da8048d997feffb5fdf3b66a5ef78a094951b9b97de149b45'
with pymupdf.open(pdf) as doc:
 im=cv.imdecode(np.frombuffer(doc.extract_image(101)['image'],np.uint8),1)
groups=['Con','GA','CGA','EGA','CEGA']
panels={}
for i,g in enumerate(groups):
 for y,name in [(23,'Origin'),(120,'Analysis')]:
  x=45+144*i
  p=im[round((y+2)*2348/977):round((y+90)*2348/977),round((x+2)*1835/764):round((x+136)*1835/764)]
  a=cv.cvtColor(p,cv.COLOR_BGR2GRAY).astype('float32')
  panels[name,g]=a-cv.GaussianBlur(a,(0,0),6)
for g in groups:
 a=panels['Origin',g]; b=panels['Analysis',g]
 print(g,cv.minMaxLoc(cv.matchTemplate(b,a[10:-10,10:-10],cv.TM_CCOEFF_NORMED))[1::2])
x,y=[panels['Origin',g] for g in ['Con','EGA']]
M=np.array([[1,0,243],[0,1,-3]],np.float32)
mask=np.zeros_like(x,dtype='uint8');mask[110:200,243:318]=1
_,M=cv.findTransformECC(y,x,M,cv.MOTION_EUCLIDEAN,(3,300,1e-7),mask,3)
print(M)
for name in ('Origin','Analysis'):
 scores=[]
 for g,h in itertools.permutations(groups,2):
  a,b=panels[name,g],panels[name,h]
  z=cv.warpAffine(a,M,(322,212),flags=cv.INTER_LINEAR|cv.WARP_INVERSE_MAP)
  s=np.s_[7:203,5:69]
  scores.append((np.corrcoef(z[s].ravel(),b[s].ravel())[0,1],g,h))
 print(name,sorted(scores,reverse=True)[:2])
