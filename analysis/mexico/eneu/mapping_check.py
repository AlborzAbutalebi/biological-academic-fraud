"""Diagnostic for ESC conversion. ENEU 2004 Q1, first quarter of the last year."""
from parse import dbf
from zipfile import ZipFile
import pandas as pd
a=dbf(ZipFile('raw/2004.zip'),'eneu_104_dbf/eneu104.dbf')
print(pd.crosstab(a['e_civ'],a['e_con']))
d=pd.DataFrame({'code':a['esc'].astype('S2').astype(object),'y':a['anios_esc'].astype(float),'class':a['clase1'].astype(object)})
q=d[d['class']==b'1'].groupby(['code','y']).size().reset_index(name='observations')
q.to_csv('mapping.csv',index=False)
print(q)
