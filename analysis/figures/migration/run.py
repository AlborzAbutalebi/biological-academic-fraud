from pathlib import Path
import itertools,cv2 as cv,numpy as np,hashlib,subprocess,csv,os,sys
from scipy.ndimage import maximum_filter
from PIL import Image
import pymupdf
cv.setNumThreads(2)
cv.setRNGSeed(0)
base=Path(os.environ.get('MIGRATION_CACHE','/tmp/migration'))
base.mkdir(parents=True,exist_ok=True)
def fetch(name,sha):
 f=base/name
 if not f.exists():
  path='figure/image?id=10.1371/journal.pone.0353621.'+name+'&size=original' if name.startswith('g') else 'file?id=10.1371/journal.pone.0353621.s001&type=supplementary'
  subprocess.run(['curl','--retry','2','-fsSL','https://journals.plos.org/plosone/article/'+path,'-o',str(f)],check=True)
 assert hashlib.sha256(f.read_bytes()).hexdigest()==sha
 if name!='s1':return np.asarray(Image.open(f).convert('RGB'))
 return f
g4=fetch('g004','05a0ef5180e1d288405f0645ead3bd15deacec0ace10161067fe1f947e1bf562')
g6=fetch('g006','66f9903d059d298560bb8ab06cb80ce8e93b72d17d1b75be7870909a41aed69d')
g8=fetch('g008','93773ac2278561ece441503ae7105fc63f8f4bf6ef9d24e1fc3cf7e372667819')
s1=fetch('s1','40e0f5bb1c74d725b6d241222abdf9c82282431d4318613c71b7457734a99e20')
def crop(g,w,x,y,a,b):
 x,y,a,b=np.rint(np.array([x,y,a,b])*g.shape[1]/w).astype(int)
 return g[y:y+b,x:x+a]
mic={}
for r,y in enumerate([512,636,822,945]):
 for k,x in enumerate([62,231,399,566]):
  im=crop(g4,1000,x+2,y+2,155,111)
  # Exclude the same rectangular area containing the scale bar and text.
  im=im[:,:,2].copy()
  im[-96:,-135:]=np.median(im)
  mic[f'4{"EEGG"[r]}-{"IMIM"[r]}-{k+1}']=im
flow={}
for name,g,w,y,xs,a in [('4A',g4,1000,56,[52,232,409,589],143),('4C',g4,1000,290,[45,227,408,588],150),('6I',g6,630,366,[29,145,261,376],95),('6J',g6,630,521,[29,145,261,376],95),('8B',g8,630,29,[154,247,340,433],77),('8D',g8,630,155,[154,247,340,433],77)]:
 for k,x in enumerate(xs):
  im=crop(g,w,x+1,y+1,a-2,a-2)
  # isolate colored points, leave out axes and quadrant labels
  flow[name+'-'+str(k+1)]=(im.max(axis=2)-im.min(axis=2))
d=pymupdf.open(s1,filetype='pdf')
blot={}
for k,info in enumerate(d[0].get_image_info(xrefs=True)):
 im=cv.imdecode(np.frombuffer(d.extract_image(info['xref'])['image'],np.uint8),0)
 label=['3B','3F','3H','5C','6B','6E','7B','7E','7H'][k//2]+('-control' if k%2 else '-target')
 blot[label]=cv.resize(im,(814,629),interpolation=cv.INTER_AREA)
sift=cv.SIFT_create(nfeatures=900,contrastThreshold=.018)
def features(im):
 kp,des=sift.detectAndCompute(im,None)
 return np.float32([k.pt for k in kp]),des
bf=cv.BFMatcher()
def check(a,b):
 (pa,da),(pb,db)=a,b
 if da is None or db is None or len(db)<2:return 0,0,0
 rev={(m.trainIdx,m.queryIdx) for m,n in bf.knnMatch(db,da,k=2) if m.distance<.76*n.distance}
 matches=[m for m,n in bf.knnMatch(da,db,k=2) if m.distance<.76*n.distance and (m.queryIdx,m.trainIdx) in rev]
 if len(matches)<3:return len(matches),0,0
 x=pa[[m.queryIdx for m in matches]]
 y=pb[[m.trainIdx for m in matches]]
 A,mask=cv.estimateAffinePartial2D(x,y,ransacReprojThreshold=3)
 if A is None:return len(matches),0,0
 pts=np.unique(np.round(x[mask.ravel()>0],1),axis=0)
 return len(matches),len(pts),round(cv.contourArea(cv.convexHull(pts)),1)
def scan(data,label):
 normal={k:features(im) for k,im in data.items()}
 flipped={k:features(cv.flip(im,1)) for k,im in data.items()}
 results=[]
 for a,b in itertools.combinations(data,2):
  for flag,fs in enumerate((normal,flipped)):
   results.append((label,a,b,flag,*check(normal[a],fs[b])))
 print(label,sorted(results,key=lambda t:t[-2:],reverse=True)[:4])
 return results
if __name__=='__main__':
 with open('matches.csv','w') as f:
  w=csv.writer(f);w.writerow('source,panelA,panelB,mirrorB,ratio_pass,unique_inliers,hull_area_px2'.split(','))
  for data,label in [(mic,'microscopy'),(flow,'flow'),(blot,'blot')]:w.writerows(scan(data,label))
