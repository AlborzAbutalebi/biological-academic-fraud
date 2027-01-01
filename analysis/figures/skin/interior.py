"""After audit.py, test agreement on interior regions of the Figure 7A match."""
import cv2 as cv,numpy as np
from pathlib import Path
import pymupdf,hashlib
pdf=Path('/tmp/skin/article.pdf')
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='943f91c864e33d8da8048d997feffb5fdf3b66a5ef78a094951b9b97de149b45'
with pymupdf.open(pdf) as doc:
 im=cv.imdecode(np.frombuffer(doc.extract_image(101)['image'],np.uint8),1)
sx=im.shape[1]/764;sy=im.shape[0]/977
def panel(k):
 x=45+144*k
 return im[round(25*sy):round(113*sy),round((x+2)*sx):round((x+136)*sx)]
def grey(a):return cv.cvtColor(a,cv.COLOR_BGR2GRAY).astype('float32')
def hp(a,sd=6):return a-cv.GaussianBlur(a,(0,0),sd)
A,B=panel(0),panel(3)
X,Y=hp(grey(A)),hp(grey(B))
M=np.array([[1,0,243],[0,1,-3]],np.float32)
mask=np.zeros_like(X,dtype='uint8')
mask[110:200,243:318]=1
_,M=cv.findTransformECC(Y,X,M,cv.MOTION_EUCLIDEAN,(3,300,1e-7),mask,3)
def align(x):
 return cv.warpAffine(x,M,(Y.shape[1],Y.shape[0]),flags=cv.INTER_LINEAR|cv.WARP_INVERSE_MAP)
def cor(x,y):return round(np.corrcoef(x.ravel(),y.ravel())[0,1],4)
def plane(x):
 u,v=np.indices(x.shape)
 mat=np.column_stack((u.ravel(),v.ravel(),np.ones(x.size)))
 return x.ravel()-mat@np.linalg.lstsq(mat,x.ravel(),rcond=None)[0]
print(A.shape,M)
for s in (np.s_[7:203,5:69],np.s_[24:184,16:55],np.s_[24:90,16:55],np.s_[115:184,16:55]):
 print(s)
 for nm,x,y in [('gray',grey(A),grey(B)),('Blue',A[:,:,0],B[:,:,0]),('Green',A[:,:,1],B[:,:,1]),('Red',A[:,:,2],B[:,:,2]),('G-R',A[:,:,1].astype(float)-A[:,:,2],B[:,:,1].astype(float)-B[:,:,2])]:
  x=x.astype('float32');y=y.astype('float32')
  a=align(x)[s]; b=y[s]
  print(nm,round(a.mean()-b.mean(),2),np.min(a),np.max(a),np.min(b),np.max(b),'raw',cor(a,b),'plane',cor(plane(a),plane(b)),'hp',*[cor(align(hp(x,z))[s],hp(y,z)[s]) for z in [2,6,12]],'sobel',*[cor(align(cv.Sobel(x,-1,i,1-i))[s],cv.Sobel(y,-1,i,1-i)[s]) for i in (1,0)])
p=align(X)[24:184,16:55]
for k in range(5):
 cc=cv.matchTemplate(hp(grey(panel(k))),p,cv.TM_CCOEFF_NORMED)
 print(k,cv.minMaxLoc(cc))
 if k==3:
  yy,xx=np.indices(cc.shape);cc[(abs(xx-16)<=5)&(abs(yy-24)<=5)]=-1
  print('exclude 5px',cv.minMaxLoc(cc))
