from concurrent.futures import ThreadPoolExecutor
import subprocess,zipfile,pathlib,hashlib
def run(y):
 url=f'https://www.inegi.org.mx/contenidos/programas/eneu/2004/microdatos/eneu_{y}_dbf.zip';f=pathlib.Path(f'raw/{y}.zip')
 if not zipfile.is_zipfile(f):subprocess.run(['curl','-fsSL','--max-time','120','--retry','1',url,'-o',f])
 if not zipfile.is_zipfile(f):print('failed',y,flush=True);return url+' FAILED'
 print(y,zipfile.ZipFile(f).namelist()[:8],flush=True)
 return url+' '+hashlib.sha256(f.read_bytes()).hexdigest()
pathlib.Path('raw').mkdir(exist_ok=True)
with ThreadPoolExecutor(4) as t:pathlib.Path('downloads.txt').write_text('\n'.join(t.map(run,range(1994,2005))))
