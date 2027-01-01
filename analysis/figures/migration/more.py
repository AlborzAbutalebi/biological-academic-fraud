from run import *
from scipy.stats import t
print("Panel,ratio_low,ratio_center,ratio_high")
for i in range(0,16,2):
 names=list(mic)[i:i+2]
 ratios=[]
 for sigma,threshold in itertools.product([2.6,3.3,4],[10,15,20,25,30]):
  counts=[]
  for name in names:
   im=mic[name].astype('float32')
   p=cv.GaussianBlur(im,(0,0),sigma)-cv.GaussianBlur(im,(0,0),18)
   maxima=(p==maximum_filter(p,size=13))&(p>threshold)
   maxima[-96:,-135:]=False
   counts.append(maxima.sum())
  ratios.append(counts[1]/counts[0])
  if sigma==3.3 and threshold==20:basecnt=counts
 print(names,basecnt,min(ratios),basecnt[1]/basecnt[0],max(ratios),sum(r>1 for r in ratios))
print("Fig 4 mean+SD read as y-pixel coordinates from g004, t test on pixel scale")
for group,a,b,c,d in [('B-HeLa',531,519,370,351),('B-Ca-Ski',501,487,278,237),('D-HeLa',1109,1095,1373,1357),('D-Ca-Ski',1127,1114,1348,1339)]:
 for delta in [0,3]:
  ts=(abs(a-c)-2*delta)*np.sqrt(3)/np.hypot(a-b+2*delta,c-d+2*delta)
  print(group,delta,ts,2*t.sf(ts,4))
for group,pair in [(mic,['4E-I-3','4E-M-1']),(flow,['4C-1','8D-1']),(blot,['3H-control','7B-target'])]:
 aa,bb=[group[n] for n in pair]
 if group is flow:bb=cv.flip(bb,1)
 print('Positive control',pair[0],check(features(aa),features(np.rot90(aa[15:aa.shape[0]*3//4,15:aa.shape[1]*3//4]))))
 if group is blot:
  pa,da=features(aa);pb,db=features(bb)
  rev={(m.trainIdx,m.queryIdx) for m,n in bf.knnMatch(db,da,k=2) if m.distance<.76*n.distance}
  matches=[m for m,n in bf.knnMatch(da,db,k=2) if m.distance<.76*n.distance and (m.queryIdx,m.trainIdx) in rev]
  x=pa[[m.queryIdx for m in matches]]
  y=pb[[m.trainIdx for m in matches]]
  A,mask=cv.estimateAffinePartial2D(x,y,ransacReprojThreshold=3)
  print('Top blot',np.column_stack([x,y])[mask.ravel()>0].round())
 if '--preview' in sys.argv:
  cv.imwrite(str(base/(pair[0]+'.png')),np.hstack([cv.resize(a,(440,350)) for a in (aa,bb)]))
