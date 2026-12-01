"""Build native reusable MATIOS Blocks and localized composition examples."""
import argparse
import base64
import hashlib
import json
from pathlib import Path
import xml.etree.ElementTree as ET

from blocks_catalog import BLOCKS, CATEGORIES, SCENARIOS, tr
from build_uml import encode, write
from import_icons import safe_svg

ROOT = Path(__file__).resolve().parents[1]
MODULE = ROOT / 'src/Matios.Architecture.Kit.Blocks'
ICONS = ROOT / 'src/Matios.Architecture.Kit.Icons'
LANGUAGES = ('en', 'es', 'pt')
THEMES = ('light', 'dark')
ACCENTS = {'purple': ('#7951C6','#B69AFF'), 'blue': ('#2563EB','#80AAFF'),
           'teal': ('#008C77','#5EE3CC'), 'cyan': ('#007A9E','#72D8F2'),
           'amber': ('#996400','#F6C766'), 'rose': ('#B34056','#FFA1B3'),
           'slate': ('#526887','#B3C2D8')}


def dimensions(kind):
    if 'lanes' in BLOCKS[kind]:
        return 1060, 530
    if kind == 'diagram-header':
        return 1060, 170
    if kind == 'technology-strip':
        return 440, 180
    return 440, 330


class Graph:
    def __init__(self, theme, language='en', localized=False, width=1180, height=1040):
        self.theme, self.language, self.localized = theme, language, localized
        self.dark = theme == 'dark'
        self.bg = '#0A1120' if self.dark else '#FFFFFF'
        self.surface = '#16233B' if self.dark else '#FFFFFF'
        self.tint = '#1E2D48' if self.dark else '#F1F5FB'
        self.line = '#334864' if self.dark else '#C5D2E4'
        self.text = '#EDF3FF' if self.dark else '#18263A'
        self.muted = '#B3C2D8' if self.dark else '#526887'
        self.model = ET.Element('mxGraphModel', {'grid':'1','gridSize':'10','page':'1','pageScale':'1',
            'pageWidth':str(width),'pageHeight':str(height),'background':self.bg,'adaptiveColors':'none'})
        self.root = ET.SubElement(self.model, 'root')
        ET.SubElement(self.root,'mxCell',id='0'); ET.SubElement(self.root,'mxCell',id='1',parent='0')

    def cell(self, id, parent, x, y, w, h, style, value='', connectable=False):
        owner = self.root
        attrs = {'id':id}
        if isinstance(value, dict):
            if self.localized:
                owner = ET.SubElement(self.root, 'object', {'id':id,'label':value['en'],
                    **{'label_'+lang:value[lang] for lang in LANGUAGES},'label_pt-br':value['pt']})
                attrs = {}
                value = None
            else:
                value = value[self.language]
        c = ET.SubElement(owner,'mxCell',{**attrs,'parent':parent,'vertex':'1',
            'style':style,'connectable':'1' if connectable else '0'})
        if value is not None:
            c.set('value', value)
        ET.SubElement(c,'mxGeometry',{'x':str(x),'y':str(y),'width':str(w),'height':str(h),'as':'geometry'})
        return c

    def box(self,id,parent,x,y,w,h,fill=None,stroke=None,rounded=True):
        return self.cell(id,parent,x,y,w,h,f'rounded={int(rounded)};arcSize=12;fillColor={fill or self.surface};strokeColor={stroke or self.line};strokeWidth=1.5;')

    def label(self,id,parent,x,y,w,h,value,size=18,color=None,bold=False,align='left'):
        return self.cell(id,parent,x,y,w,h,f'text;html=0;whiteSpace=wrap;overflow=hidden;verticalAlign=middle;align={align};fontFamily=Arial;fontSize={size};fontStyle={int(bold)};fontColor={color or self.text};fillColor=none;strokeColor=none;',value)

    def icon(self,id,parent,x,y,identity,size=58):
        data=(ICONS/f'assets/{self.theme}/{identity}.svg').read_bytes()
        uri='data:image/svg+xml,'+base64.b64encode(data).decode()
        return self.cell(id,parent,x,y,size,size,'shape=image;imageAspect=1;aspect=fixed;image='+uri+';')

    def group(self,id,parent,x,y,w,h):
        return self.cell(id,parent,x,y,w,h,'group;recursiveResize=1;',connectable=True)

    def block(self,kind,id,x,y,parent='1'):
        spec=BLOCKS[kind];w,h=dimensions(kind);accent=ACCENTS[spec['accent']][int(self.dark)]
        if 'lanes' in spec:
            self.cell(id,parent,x,y,w,h,f'swimlane;horizontal=1;startSize=84;collapsible=0;container=1;dropTarget=1;recursiveResize=0;rounded=1;arcSize=10;fillColor={self.tint};swimlaneFillColor={self.bg};strokeColor={self.line};strokeWidth=2;',connectable=True)
            self.icon(id+'-icon',id,22,13,spec['icon'])
            self.label(id+'-title',id,94,18,w-130,45,spec['title'],25,bold=True)
            count=len(spec['lanes']);lane_width=(w-48-20*(count-1))/count
            for index,title in enumerate(spec['lanes']):
                lane=id+'-lane-'+str(index)
                self.cell(lane,id,24+index*(lane_width+20),108,lane_width,398,
                    f'swimlane;horizontal=1;startSize=48;collapsible=0;container=1;dropTarget=1;recursiveResize=0;rounded=1;arcSize=8;fillColor={self.tint};swimlaneFillColor={self.surface};strokeColor={self.line};fontFamily=Arial;fontSize=18;fontStyle=1;fontColor={accent};',title,connectable=True)
            return
        self.group(id,parent,x,y,w,h)
        self.box(id+'-shadow',id,4,5,w,h,fill=self.tint,stroke='none')
        self.box(id+'-frame',id,0,0,w,h)
        self.box(id+'-rail',id,0,18,5,h-36,accent,'none',False)
        if kind=='diagram-header':
            self.icon(id+'-icon',id,24,26,spec['icon'],70)
            self.label(id+'-title',id,116,24,900,44,tr('Architecture view title','Título de la vista de arquitectura','Título da visão de arquitetura'),28,bold=True)
            self.label(id+'-scope',id,116,72,900,34,tr('Scope: define audience and boundary','Alcance: define audiencia y límite','Escopo: defina público e limite'),20,self.muted)
            self.label(id+'-metadata',id,116,119,900,30,tr('Owner: specify  ·  Revision: draft  ·  Date: specify','Equipo: indicar  ·  Revisión: borrador  ·  Fecha: indicar','Equipe: informar  ·  Revisão: rascunho  ·  Data: informar'),18,accent)
            return
        if kind=='technology-strip':
            self.label(id+'-title',id,24,12,392,30,spec['title'],20,accent,True)
            names=['.NET Core','PostgreSQL','Docker']
            for index,(identity,name) in enumerate(zip(spec['technologies'],names)):
                xx=20+index*138
                self.icon(id+'-technology-'+str(index),id,xx+33,51,identity,64)
                self.label(id+'-name-'+str(index),id,xx,124,130,30,name,18,align='center')
            return
        self.box(id+'-header',id,12,12,w-24,88,self.tint,'none')
        self.icon(id+'-icon',id,24,26,spec['icon'])
        self.label(id+'-title',id,98,22,316,68,spec['title'],23,accent,True)
        if 'checks' in spec:
            for index,title in enumerate(spec['checks']):
                yy=119+index*56
                self.box(id+'-check-'+str(index),id,26,yy+10,24,24,self.surface,accent,False)
                self.label(id+'-check-label-'+str(index),id,66,yy,346,44,title)
            self.label(id+'-status',id,24,290,392,26,tr('Status: review pending','Estado: revisión pendiente','Estado: revisão pendente'),18,self.muted)
        else:
            for index,(title,value) in enumerate(spec['fields']):
                yy=110+index*64
                if index:
                    self.box(id+'-divider-'+str(index),id,24,yy-3,392,1,self.line,'none',False)
                self.label(id+'-key-'+str(index),id,24,yy,140,58,title,18,self.muted)
                self.label(id+'-value-'+str(index),id,180,yy,236,58,value,18)
        self.box(id+'-accent',id,w-66,h-12,42,3,accent,'none',False)

    def ticket(self,id,parent,title,identity,y=70):
        self.group(id,parent,18,y,280,110)
        self.box(id+'-frame',id,0,0,280,110)
        self.icon(id+'-icon',id,14,21,identity,50)
        self.label(id+'-label',id,78,16,186,78,title,20,bold=True)

    def edge(self,id,source,target,label,x,y,vertical=False):
        anchors='exitX=0.5;exitY=1;entryX=0.5;entryY=0;' if vertical else 'exitX=1;exitY=0.5;entryX=0;entryY=0.5;'
        e=ET.SubElement(self.root,'mxCell',{'id':id,'parent':'1','edge':'1','source':source,'target':target,
            'value':label[self.language],'style':f'edgeStyle=orthogonalEdgeStyle;rounded=1;endArrow=block;endFill=1;strokeWidth=2;fontFamily=Arial;fontSize=18;fontColor={self.text};labelBackgroundColor={self.bg};strokeColor={ACCENTS["cyan"][int(self.dark)]};'+anchors})
        geom=ET.SubElement(e,'mxGeometry',{'relative':'1','as':'geometry'})
        points=ET.SubElement(geom,'Array',{'as':'points'});ET.SubElement(points,'mxPoint',{'x':str(x),'y':str(y)})


def library_entries():
    result=[]
    for kind,spec in BLOCKS.items():
        for theme in THEMES:
            g=Graph(theme,localized=True);g.block(kind,'block',0,0);w,h=dimensions(kind)
            result.append({'id':f'blocks-{kind}-{theme}','title':' / '.join(dict.fromkeys(spec['title'].values()))+f' [{theme}]',
                'w':w+4,'h':h+5,'xml':encode(g.model),'tags':'MATIOS Blocks '+kind+' '+spec['category']})
    return result


def sample(slug,language,theme):
    title,kinds=SCENARIOS[slug];g=Graph(theme,language)
    g.box('canvas','1',0,0,1180,1040,g.bg,'none',False)
    g.box('page-accent','1',46,30,74,4,ACCENTS['purple'][int(g.dark)],'none',False)
    g.label('page-title','1',44,54,1092,70,title,30,bold=True)
    g.label('page-subtitle','1',44,130,1092,40,tr('MATIOS Blocks · Reusable native compositions','MATIOS Blocks · Composiciones nativas reutilizables','MATIOS Blocks · Composições nativas reutilizáveis'),20,g.muted)
    if slug in ('platform-composition','environment-comparison'):
        kind=kinds[0];g.block(kind,'workspace',60,210)
        g.block('service-contract','nested-service',22,60,'workspace-lane-0')
        g.block('data-product' if slug=='platform-composition' else 'dependency-profile','nested-data',22,60,'workspace-lane-1')
        g.block('technology-strip','stack',60,790)
    elif slug=='delivery-review':
        g.block('delivery-board','workspace',60,200)
        for index,(label,icon) in enumerate([(tr('Define contract','Definir contrato','Definir contrato'),'concept-clipboard-list'),(tr('Implement service','Implementar servicio','Implementar serviço'),'concept-hammer'),(tr('Review evidence','Revisar evidencia','Revisar evidências'),'concept-file-check')]):
            g.ticket('ticket-'+str(index),'workspace-lane-'+str(index),label,icon)
        g.block('review-checklist','review',660,760)
        # Extend this page to fit the full checklist without shrinking text.
        g.model.set('pageHeight','1200');g.root.find("mxCell[@id='canvas']/mxGeometry").set('height','1200')
    elif slug=='decision-and-risk':
        g.block('decision-record','decision',60,220);g.block('risk-card','risk',660,220)
        g.block('assumption-card','assumption',60,630)
    elif slug=='presentation-and-measurement':
        g.block('diagram-header','context',60,220);g.block('technology-strip','stack',60,460)
        g.block('metric-card','metric',660,460)
    else:
        g.block(kinds[0],'first',60,240);g.block(kinds[1],'second',660,240)
        g.block('technology-strip','stack',60,700)
        if slug=='service-and-event':
            g.edge('publishes','first','second',tr('Publishes','Publica','Publica'),580,405)
    note=tr('Edit fields individually. Replace the SVG icon to identify your technology. Move a group to keep its contents together.',
            'Edita cada campo. Reemplaza el icono SVG por tu tecnología. Mueve un grupo para conservar juntos sus elementos.',
            'Edite cada campo. Substitua o ícone SVG pela sua tecnologia. Mova um grupo para manter seus elementos juntos.')
    height=int(g.model.get('pageHeight'));g.label('page-note','1',44,height-62,1092,52,note,18,g.muted)
    f=ET.Element('mxfile',host='app.diagrams.net',type='device')
    ET.SubElement(f,'diagram',id=f'blocks-{slug}-{language}-{theme}',name=title[language]).append(g.model)
    return ET.tostring(f,encoding='utf-8',xml_declaration=True)


def generate(destination=ROOT):
    module=destination/'src/Matios.Architecture.Kit.Blocks'
    entries=library_entries();lib=ET.Element('mxlibrary');lib.text=json.dumps(entries,ensure_ascii=False,separators=(',',':'))
    write(module/'MATIOS_Blocks.xml',ET.tostring(lib,encoding='utf-8',xml_declaration=True))
    sections=[]
    for category,title in CATEGORIES.items():
        selected=[e for e in entries if BLOCKS[e['id'][7:].rsplit('-',1)[0]]['category']==category]
        sections.append({'title':{'main':title['en'],**title,'pt-br':title['pt']},'data':selected,'expand':False,'tags':'MATIOS Blocks '+category})
    config={'translateDiagrams':True,'defaultLibraries':'general;matios-blocks','libraries':[{'title':{'main':'MATIOS Extensions'},'entries':[{'id':'matios-blocks','title':{'main':'MATIOS Blocks',**{l:'MATIOS Blocks' for l in (*LANGUAGES,'pt-br')}},'libs':sections}]}]}
    write(module/'MATIOS_Blocks_Configuration.json',json.dumps(config,ensure_ascii=False,indent=2)+'\n')
    examples=[]
    for language in LANGUAGES:
        lines=[f'# MATIOS Blocks · {language.upper()}','', '[Gallery](../../../src/Matios.Architecture.Kit.Blocks/gallery.html) · [Guide](../../../src/Matios.Architecture.Kit.Blocks/README.md)','']
        for slug,(title,_) in SCENARIOS.items():
            for theme in THEMES:
                path=f'samples/{language}/blocks/{slug}/{theme}/architecture.drawio';data=sample(slug,language,theme)
                write(destination/path,data);write((destination/path).with_suffix('.xml'),data)
                examples.append({'path':path,'language':language,'theme':theme,'scenario':slug,'title':title[language]})
                lines.append(f'- [{title[language]} · {theme}]({slug}/{theme}/architecture.drawio) · [SVG]({slug}/{theme}/architecture.svg) · [PNG]({slug}/{theme}/architecture.png)')
        write(destination/f'samples/{language}/blocks/README.md','\n'.join(lines)+'\n')
    used={b['icon'] for b in BLOCKS.values()} | {i for b in BLOCKS.values() for i in b.get('technologies',[])} | {'concept-clipboard-list','concept-hammer','concept-file-check'}
    catalog=json.loads((ICONS/'catalog.json').read_text(encoding='utf-8'))
    sources=[]
    for icon in catalog['icons']:
        if icon['id'] not in used:continue
        for theme in THEMES:
            write(module/f'assets/{theme}/{icon["id"]}.svg',(ICONS/f'assets/{theme}/{icon["id"]}.svg').read_bytes())
        write(module/icon['source'],(ICONS/icon['source']).read_bytes())
        sources.append(icon)
    assert len(sources)==len(used)
    for p in (ICONS/'licenses').iterdir():write(module/'licenses'/p.name,p.read_bytes())
    write(module/'sources.json',json.dumps({'providers':catalog['providers'],'icons':sources},ensure_ascii=False,indent=2)+'\n')
    manifest={'module':'Matios.Architecture.Kit.Blocks','status':'preview','distinctBlocks':len(BLOCKS),'entries':len(entries),'categories':CATEGORIES,'languages':list(LANGUAGES),'themes':list(THEMES),'examples':examples,'blocks':BLOCKS,'scenarios':{slug:{'titles':title,'blocks':kinds} for slug,(title,kinds) in SCENARIOS.items()}}
    write(module/'manifest.json',json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
    template=(ROOT/'scripts/blocks_gallery.html').read_text(encoding='utf-8')
    write(module/'gallery.html',template.replace('__MANIFEST__',json.dumps(manifest,ensure_ascii=False).replace('</','<\\/')))
    print(f'Built {len(BLOCKS)} blocks, {len(entries)} entries and {len(examples)} examples.')


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--destination',type=Path,default=ROOT)
    generate(p.parse_args().destination)
