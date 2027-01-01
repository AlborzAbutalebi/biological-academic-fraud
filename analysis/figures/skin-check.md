# Second check of Figure 7A

The right edge of Con and the left edge of EGA show a common microscopic field in [He et al., Figure 7A](https://pmc.ncbi.nlm.nih.gov/articles/PMC11914521/#fig7). The shared area is roughly one quarter of each field by width. The dispersed bright cells, chain of cells and small loop agree in position and shape. The matching area is visible in the original row before the analysis overlays. Comparing a field with its own analysis would be expected and was excluded.

A second method searched every other field for the rightmost 54 × 189 pixels of each trimmed original. This check knew the suspect pair, but estimated positions by exhaustive translation. Con against EGA gave normalized grayscale correlation **0.826**. The highest of 19 other ordered comparisons was 0.203. After subtracting a Gaussian blur the scores were 0.729 and 0.108. These scores describe agreement, without providing a probability of misconduct.

Splitting the Con template into equal thirds and separately locating each in EGA yielded the following best matches. Coordinates refer to the trimmed EGA field.

| Strip | EGA x | EGA y | Grayscale correlation |
|---|---:|---:|---:|
| Upper | 16 | 13 | 0.863 |
| Middle | 15 | 76 | 0.903 |
| Lower | 14 | 139 | 0.938 |

Horizontal drift of two pixels over three strips makes exact pixel identity an inappropriate requirement. The central offset implies an approximately 250-pixel translation across images about 336 pixels wide.

The [article](https://doi.org/10.1016/j.mtbio.2025.101612) describes representative tube-formation images and compares Con and EGA as separate groups. No shared field is specified. Overlap between adjacent views of one well would be ordinary, and a selection or labeling error could place those views in separate columns. The evidence warrants checking the original image sequence, sample map and ImageJ data used for Figure 7D. It cannot establish which label is correct, whether repeated fields entered the counts, or intent. The migration measurements in 7B–C and 7E–F are separate endpoints.

## Reproduction

Run [the primary script](skin/audit.py) first to retrieve and verify the PDF. The following Python code uses PDF object 101 and the same dependencies.

```python
from itertools import permutations
import cv2 as cv
import numpy as np
import pymupdf
doc=pymupdf.open('/tmp/skin/article.pdf')
x=cv.imdecode(np.frombuffer(doc.extract_image(101)['image'],np.uint8),0).astype('float32')
f=[x[62:271,a:a+319] for a in (115,463,810,1158,1501)]
def test(a,b):
 t=a[10:-10,-54:]
 v=cv.matchTemplate(b,t,cv.TM_CCOEFF_NORMED)
 return cv.minMaxLoc(v)[1::2]
for a in (f,[o-cv.GaussianBlur(o,(0,0),4) for o in f]):
 print(sorted([(round(test(a[i],a[j])[0],4),i,j,test(a[i],a[j])[1]) for i,j in permutations(range(5),2)],reverse=True)[:5])
 v,(p,q)=test(a[0],a[3])
 L=a[0][10:-10,-54:]
 R=a[3][q:q+189,p:p+54]
 print([round(float(np.corrcoef(t.ravel(),u.ravel())[0,1]),4) for t,u in zip(np.split(L,3),np.split(R,3))])
for o in (f,[o-cv.GaussianBlur(o,(0,0),4) for o in f]):
 for k in range(3):
  s=10+k*63
  t=o[0][s:s+63,-54:]
  v=cv.matchTemplate(o[3],t,cv.TM_CCOEFF_NORMED)
  print(k,cv.minMaxLoc(v)[1::2])

```
