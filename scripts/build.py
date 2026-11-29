"""Rebuild root definitions from module XML. Does not modify legacy installer."""
from pathlib import Path
import json, xml.etree.ElementTree as ET
from validate import ROOT,library

def main():
    core=library(ROOT/'src/Matios.Architecture.Kit.Core/MATIOS_Core.xml')
    c4=library(ROOT/'src/Matios.Architecture.Kit.C4/MATIOS_C4.xml')
    cfg=json.loads((ROOT/'MATIOS_DrawIO_Configuration.json').read_text())
    for entry,data in zip(cfg['libraries'][0]['entries'],[core,c4]):
        entry['libs'][0]['data']=data
    for n in ['Core','C4']:
        p=ROOT/f'src/Matios.Architecture.Kit.{n}/MATIOS_{n}.xml'
        (ROOT/f'MATIOS_{n}.xml').write_bytes(p.read_bytes())
    # Keep historical insertion order, where the final eight Core edges follow C4.
    p=ROOT/'MATIOS_Complete.xml';root=ET.parse(p).getroot()
    root.text=json.dumps(core[:-8]+c4+core[-8:],ensure_ascii=False,separators=(',',':'))
    ET.ElementTree(root).write(p,encoding='utf-8')
    (ROOT/'MATIOS_DrawIO_Configuration.json').write_text(json.dumps(cfg,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print('Root XML/JSON regenerated. Rebuild installer before release; byte-level check may fail until installer is refreshed.')
if __name__=='__main__':main()
