from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import json,subprocess,hashlib,zipfile
url='https://www.inegi.org.mx/app/api/descarga/componente/descargamasiva/lista/archivoscompaginacion?tema=0&subtema=0&areaGeografica=0&proyecto=0&anio=0&tipodocto=4&agrupacion=VG9kYXM=&idBiinegi=1074&desde=1&hasta=1000&textoBuscar=&ordenar=orden&ingles=0&datosAbiertos=0&orden='
if not Path('files2.json').exists():subprocess.run(['curl','-fsSL',url,'-o','files2.json'],check=True)
def run(y):
 path=Path('raw/'+str(y)+'.zip')
 url='https://www.inegi.org.mx/contenidos'+next(row['pathLogico'] for row in json.load(open('files2.json')) if row['pathLogico'].endswith('_'+str(y)))+'_dbf.zip'
 if not path.exists():subprocess.run(['curl','-fsSL',url,'-o',str(path)],check=True)
 print(url,path.stat().st_size,zipfile.ZipFile(path).namelist()[:15],flush=True)
 return url+' '+hashlib.sha256(path.read_bytes()).hexdigest()
Path('raw').mkdir(exist_ok=True)
with ThreadPoolExecutor(4) as pool:Path('downloads.txt').write_text('\n'.join(pool.map(run,[2004,2003,2002,2001,2000])))
