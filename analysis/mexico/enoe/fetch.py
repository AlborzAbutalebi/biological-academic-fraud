from concurrent.futures import ThreadPoolExecutor
import pathlib,zipfile,subprocess,hashlib
def load(t):
 url='https://www.inegi.org.mx/contenidos/programas/enoe/15ymas/microdatos/'+t+'_csv.zip'
 p=pathlib.Path('raw',t+'.zip')
 if not zipfile.is_zipfile(p):
  subprocess.run(['curl','-fsSL','--retry','2','--max-time','150',url,'-o',str(p)])
 if zipfile.is_zipfile(p):
  print(t,p.stat().st_size,[x for x in zipfile.ZipFile(p).namelist() if 'sdem' in x.lower()][:2],flush=True)
  return url+' '+hashlib.sha256(p.read_bytes()).hexdigest()
 print(t,'FAIL',flush=True)
 return url+' FAILED'
pathlib.Path('raw').mkdir(exist_ok=True)
with ThreadPoolExecutor(4) as tp:
 pathlib.Path('downloads.txt').write_text('\n'.join(tp.map(load,[f'{y}trim{q}' for y in range(2005,2009) for q in range(1,5)])))
