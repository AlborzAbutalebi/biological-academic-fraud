"""Typeset the three Markdown papers with Latin Modern from TeX Live."""
from pathlib import Path
import re
import subprocess
import markdown
import weasyprint

style = """
@page {size:A4;margin:23mm 27mm 24mm;@bottom-center{content:counter(page);font:10pt LM}}
body {font:11pt/1.28 LM,serif;margin:0;color:black}
h1 {font:normal 20pt/1.13 LM;text-align:center;margin:7pt 0}
h1+p,h1+p+p {text-align:center;text-indent:0;margin:8pt auto}
h1+p strong {font-weight:normal;font-size:12pt}
h1+p+p {font-size:10pt;margin:13pt auto 20pt}
p {text-align:justify;hyphens:auto;margin:0;orphans:3;widows:3}
p+p {text-indent:15pt}
h2,h3 {font:bold 13pt/1.2 LM;margin:13pt 0 6pt;break-after:avoid}
h3 {font-size:11pt}
h2:first-of-type {text-align:center;font-size:10pt;margin-bottom:4pt}
h2:first-of-type+p {font-size:10pt;margin:0 20pt 16pt}
a {color:black;text-decoration:none}
table {width:100%;font-size:9pt;line-height:1.18;border-collapse:collapse;
       break-inside:avoid;margin:6pt auto 9pt;border-block:1pt solid black;
       border-top:1pt solid black;border-bottom:1pt solid black}
thead {border-bottom:.5pt solid black}
td,th {padding:2.7pt 2pt;text-align:left}
.caption {text-indent:0;text-align:left;font-size:10pt;margin-top:8pt;break-after:avoid}
.next {break-before:page;margin-top:0}
"""
for variant, weight, slant in [('regular','normal','normal'),('bold','bold','normal'),('italic','normal','italic')]:
    path = subprocess.check_output(['kpsewhich',f'lmroman10-{variant}.otf'],text=True).strip()
    style += f'@font-face{{font-family:LM;src:url("{Path(path).as_uri()}");font-weight:{weight};font-style:{slant}}}'

for name in ('mexico','sweden','young-lives'):
    p = Path('papers',name+'.md')
    source = p.read_text()
    t = markdown.markdown(source,extensions=['tables'])
    t = re.sub(r'<a href="\.\./[^"]+">([^<]+)</a>',r'\1',t)
    t = t.replace('<p><strong>Table ', '<p class="caption"><strong>Table ')
    for sec in {'mexico':[3],'sweden':[3],'young-lives':[3,4]}[name]:
        t = t.replace('<h2>'+str(sec)+'.','<h2 class="next">'+str(sec)+'.')
    if name=='mexico':
        t = t.replace('class="caption"><strong>Table 2.', 'class="caption next"><strong>Table 2.')
    css = style + {'mexico':'body{font-size:10pt;line-height:1.21}table{font-size:8.6pt}', 'sweden':'body{font-size:10.3pt;line-height:1.21}', 'young-lives':''}[name]
    doc = weasyprint.HTML(string=f'<html lang="en"><title>{source.splitlines()[0][2:]}</title><style>{css}</style><body>{t}</body></html>').render()
    doc.write_pdf(p.with_suffix('.pdf'))
    print(name,len(doc.pages))
