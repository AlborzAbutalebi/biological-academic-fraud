"""Independent numerical alignment and evidence plot for the selected Figure 7A match."""
from pathlib import Path
import csv
import cv2 as cv
import numpy as np
from PIL import Image, ImageDraw, ImageFont
# Load the extraction and boundary-measurement portion without the pair search.
from audit import root, panels, groups, itertools

def texture(a):
    s=cv.cvtColor(a,cv.COLOR_BGR2GRAY).astype('float32')
    return s-cv.GaussianBlur(s,(0,0),6)
A=panels['7A_Con']; B=panels['7A_EGA']
X,Y=texture(A),texture(B)
# Fit rigid transformation on the lower portion only. Coordinates map EGA to Con.
M=np.array([[1,0,243],[0,1,-3]],np.float32)
mask=np.zeros_like(X,dtype='uint8')
mask[110:200,243:318]=1
_,M=cv.findTransformECC(Y,X,M,cv.MOTION_EUCLIDEAN,(3,300,1e-7),mask,3)
def align(x):
    return cv.warpAffine(x,M,(Y.shape[1],Y.shape[0]),flags=cv.INTER_LINEAR|cv.WARP_INVERSE_MAP)
print('EGA to Con',M)
def cor(x,y):
    return np.corrcoef(x.ravel(),y.ravel())[0,1]
s=np.s_[7:203,5:69]
rows=[]
for i,j in itertools.permutations(groups,2):
    x,y=align(texture(panels['7A_'+i])),texture(panels['7A_'+j])
    rows.append([i,j,cor(x[s],y[s]),cor(x[7:90,5:69],y[7:90,5:69]),cor(x[115:200,5:69],y[115:200,5:69])])
with (root/'correlations.csv').open('w',newline='') as f:
    writer=csv.writer(f); writer.writerow(['right_edge','left_edge','r_all','r_upper','r_lower']);writer.writerows(rows)
r=max(rows,key=lambda a:a[2]);print('Best',r,'next',sorted(rows,key=lambda a:a[2])[-2])
assert r[:2]==['Con','EGA'] and r[3]>.8
xx=align(X)
print('bands', [cor(xx[h:h+30,5:69],Y[h:h+30,5:69]) for h in (5,35,65,95,125,155)])
print('projected overlap fraction',align(np.ones_like(X)).mean())
# Plot the unwarped extracted panels and the matched strips. All derived from the CC BY source.
out=Image.new('RGB',(1280,1080),'white')
draw=ImageDraw.Draw(out)
def label(x,y,text,size=24,bold=False,fill='#152432'):
    for font in (['Arial Bold.ttf','DejaVuSans-Bold.ttf'] if bold else ['Arial.ttf','DejaVuSans.ttf']):
        try:
            f=ImageFont.truetype(font,size); break
        except OSError:
            f=ImageFont.load_default(size=size)
    draw.text((x,y),text,fill=fill,font=f)
def paste(img,x,y,w,h):
    out.paste(Image.fromarray(img).resize((w,h),Image.Resampling.BILINEAR),(x,y))
label(38,28,'Overlapping cell patterns in Figure 7A',37,True)
label(38,83,'He et al. (2025)   /   Tube formation assay   /   Different treatment labels',23)
for pos,img,l in [(40,A,'Con'),(655,B,'EGA')]:
    label(pos,138,l,25,True)
    paste(img[:,:,::-1],pos,180,580,382)
    box=np.float32([[5,7],[69,7],[69,203],[5,203],[5,7]])
    if pos==40:box=box@M[:,:2].T+M[:,2]
    draw.line([(pos+round(u*580/322),180+round(v*382/212)) for u,v in box],fill='#ffd737',width=4)
for x,z,l in [(40,xx[s],'Con'),(224,Y[s],'EGA'),(408,xx[s]-Y[s],'Difference')]:
    label(x,594,l,22,True)
    paste(np.clip(128+5*z,0,255).astype('uint8'),x,633,120,368)
label(594,615,'Corresponding strips',28,True)
label(594,667,'The right edge of Con matches the left edge of EGA.',22)
label(594,713,'Texture correlation across the marked region',22)
label(594,752,f'r = {r[2]:.3f}',33,True,'#186661')
label(594,818,'Con was aligned to EGA by rotation and translation.',22)
label(594,854,'The lower strips show grayscale detail after local',22)
label(594,885,'background removal and equal contrast enhancement.',22)
label(594,920,'Gray in the difference image means little change.',22)
label(40,1030,'Source  He et al., Materials Today Bio (2025), Fig. 7A, doi.org/10.1016/j.mtbio.2025.101612   /   CC BY 4.0   /   Cropped and annotated',18)
out.save(root/'overlap.png')
