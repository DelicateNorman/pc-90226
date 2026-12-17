"""Optional reader's PDF. The linked Markdown files are the source."""
from pathlib import Path
import subprocess

parts='result swap orthogonal reference scale functional remainder compare collect finish scope'.split()
doc=[]
for key in parts:
    p=Path(key+'.md').read_text()
    for name in parts:p=p.replace(']('+name+'.md)','](#'+name+')')
    title,rest=p.split('\n',1)
    if doc:doc.append(r'\clearpage')
    doc.append(title+' {#'+key+'}\n'+rest)
subprocess.run(['pandoc','-f','markdown','-o','proof.pdf','-H','layout.tex',
 '-V','geometry:margin=23mm','-V','papersize:a4','-V','fontsize=11pt',
 '-V','colorlinks=true','-V','fontfamily:newtxtext'],input='\n\n'.join(doc),text=True,check=True)
