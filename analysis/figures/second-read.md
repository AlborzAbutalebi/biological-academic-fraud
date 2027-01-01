# Independent check of the GhGT23 photographs

The two apparent matches in Figure 7A persist in the [publisher PDF, page 9](https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2023.1144650/pdf#page=9). This second analysis used the same published artwork and knew which pairs to test. It checks the extraction and measurement, without independently authenticating the photographs.

The [article](https://doi.org/10.3389/fpls.2023.1144650) identifies L24, L29 and L36 as independent plant lines. The caption assigns a separate column to each. In the upper row the L29 and L36 leaf clusters, pale spots and gaps coincide. In the lower row L24 and L36 share the arrangement of individual seedlings and looping roots. All three transgenic lines experienced the same conditions within each row. The images are labeled by line, so a common treatment alone does not explain the matches.

| Pair | Grayscale correlation | High-pass correlation |
|---|---:|---:|
| Untreated L29 and L36 | 0.9611 | 0.9129 |
| Mannitol L24 and L36 | 0.9113 | 0.8091 |
| Maximum among the other 26 pairs | 0.2160 | 0.1939 |

These are descriptive matches. The 26 comparisons are neither independent trials nor a calibrated false-positive distribution. Assembly by accidental copying could explain both appearances of the L36 column. Only original photos and a file-to-line map can resolve which labels are correct. Figure 7C uses a later survival endpoint, so the photographs cannot validate or disprove the survival counts.

A separate label issue is visible in [Figure 9, page 10](https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2023.1144650/pdf#page=10). The photos list WT, L24, L29 and L36. The bar chart lists WT, L1, L24 and L36. A typographical error is possible. Check the two middle categories against the plotting data before assigning estimates to individual lines.

## Reproduction

Use Python 3, OpenCV, NumPy, curl and Poppler. The first extracted JPEG is PDF object 199, dimensions 1907 × 1040, SHA-256 `345deb77b6f88503f6507874e3e64f1bb498b16ec7afb736e1408cf34feefd45`. Crops use zero-based, end-exclusive coordinates. Normalize size, trim 10 pixels from all edges and allow up to five pixels of translation with reflected padding. Repeat after subtracting a Gaussian blur to test whether broad brightness variations explain the result.

```sh
curl -fsSL https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2023.1144650/pdf -o paper.pdf
pdfimages -f 9 -l 9 -j paper.pdf e
```

Indices 0–3 represent the upper row from left to right, 4–7 the lower row. Output tuples contain maximum correlation, indices and match location. Location (5, 5) is zero translation.

```python
from itertools import combinations
import cv2 as cv, numpy as np
frame=cv.imread('e-000.jpg')
raw=[]
for ymin,ymax in ((46,254),(257,452)):
 for x0,x1 in ((441,710),(713,981),(983,1251),(1254,1515)):
  img=frame[ymin:ymax,x0:x1]
  tile=cv.resize(img,(250,188),interpolation=cv.INTER_AREA)[10:-10,10:-10]
  raw.append(cv.cvtColor(tile,cv.COLOR_BGR2GRAY).astype('float32'))
def ncc(i,j):
 big=cv.copyMakeBorder(i,5,5,5,5,cv.BORDER_REFLECT)
 return cv.minMaxLoc(cv.matchTemplate(big,j,cv.TM_CCOEFF_NORMED))[1::2]
def high(i): return i-cv.GaussianBlur(i,(0,0),4)
for series in [raw,[high(x) for x in raw]]:
 print(sorted([(round(ncc(series[i],series[j])[0],4),i,j,ncc(series[i],series[j])[1]) for i,j in combinations(range(8),2)], reverse=True))
```

The [Crossref record](https://api.crossref.org/works/10.3389/fpls.2023.1144650) showed no linked update. Searches for the DOI on indexed PubPeer pages and for the gene name with Figure 7, L36, duplication and corrections yielded no prior report of this issue. Direct PubPeer search was unavailable. These checks cannot establish priority or exclude prior private reports.
