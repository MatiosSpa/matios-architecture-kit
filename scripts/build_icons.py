"""Build the optional MATIOS Icons collection entirely from vendored SVG sources."""
import argparse
import base64
import copy
import hashlib
import html
import json
from pathlib import Path
import xml.etree.ElementTree as ET
from build_uml import encode, write
from import_icons import MODULE, ROOT, safe_svg
from icons_catalog import tr

LANGUAGES=('en','es','pt')
THEMES=('light','dark')
SVG='http://www.w3.org/2000/svg'
ET.register_namespace('',SVG)
SCENARIOS={
 'backend-stack':(tr('Backend technology stack','Tecnologías del backend','Tecnologias do backend'),['brand-vscode','brand-csharp','brand-dotnetcore','brand-postgresql','brand-redis','brand-rabbitmq','brand-docker','brand-kubernetes','brand-azure','brand-opentelemetry','brand-grafana','brand-github']),
 'delivery-toolchain':(tr('Delivery toolchain','Herramientas de entrega','Ferramentas de entrega'),['brand-git','brand-github','brand-githubactions','brand-nuget','brand-docker','brand-harbor','brand-terraform','brand-argocd','brand-kubernetes','brand-pytest','brand-playwright','brand-sonarqube']),
 'data-toolbox':(tr('Data platform toolbox','Herramientas de plataforma de datos','Ferramentas de plataforma de dados'),['brand-python','brand-apacheairflow','brand-apachekafka','brand-apachespark','brand-postgresql','brand-clickhouse','brand-duckdb','brand-pandas','brand-numpy','file-parquet','file-avro','file-csv']),
 'ai-workbench':(tr('AI workbench','Herramientas de inteligencia artificial','Ferramentas de inteligência artificial'),['brand-python','brand-jupyter','brand-pytorch','brand-tensorflow','brand-huggingface','brand-ollama','brand-scikitlearn','brand-opencv','concept-brain-circuit','concept-bot','concept-book-open','concept-fingerprint']),
 'security-operations':(tr('Security and operations toolbox','Herramientas de seguridad y operaciones','Ferramentas de segurança e operações'),['brand-vault','brand-okta','brand-oauth','brand-jwt','brand-wireguard','brand-opentelemetry','brand-prometheus','brand-grafana','concept-shield-check','concept-key-round','concept-siren','concept-radar']),
 'file-formats':(tr('Files, formats and packages','Archivos, formatos y paquetes','Arquivos, formatos e pacotes'),['file-json','file-xml','file-yaml','file-pdf','file-docx','file-xlsx','file-zip','file-nupkg','file-whl','file-drawio','file-pem','file-sql']),
 'icon-composition':(tr('Independent icons in a diagram','Iconos independientes en un diagrama','Ícones independentes em um diagrama'),['concept-user','brand-react','brand-dotnetcore','brand-postgresql','brand-redis','brand-rabbitmq'])
}

def catalog():
    return json.loads((MODULE/'catalog.json').read_text(encoding='utf-8'))

def glyph(icon,theme,metadata):
    color=metadata['categories'][icon['category']][theme]
    root=ET.Element('{'+SVG+'}svg',{'width':'80','height':'80','viewBox':'0 0 80 80'})
    if icon['kind']=='file':
        family={'structured':'data','documents':'languages','code':'frameworks','packages':'security','media':'observability','security':'security','diagrams':'cloud'}[icon['fileGroup']]
        color=metadata['categories'][family][theme]
        # Original MATIOS document glyph. Text identifies the format, not an application logo.
        paper='#F5F7FC' if theme=='light' else '#16233B'
        ET.SubElement(root,'{'+SVG+'}path',{'d':'M17 5 H48 L65 22 V72 Q65 76 61 76 H19 Q15 76 15 72 V9 Q15 5 17 5 Z','fill':paper,'stroke':color,'stroke-width':'2'})
        ET.SubElement(root,'{'+SVG+'}path',{'d':'M48 5 V22 H65','fill':'none','stroke':color,'stroke-width':'2','stroke-linejoin':'round'})
        ET.SubElement(root,'{'+SVG+'}rect',{'x':'8','y':'35','width':'64','height':'25','rx':'5','fill':color})
        extension=icon['extension'];size='9' if len(extension)>8 else '11' if len(extension)>5 else '15'
        ET.SubElement(root,'{'+SVG+'}text',{'x':'40','y':'52','text-anchor':'middle','font-family':'Arial,Helvetica,sans-serif','font-size':size,'font-weight':'700','fill':'#FFFFFF' if theme=='light' else '#0A1120'}).text=extension
        ET.SubElement(root,'{'+SVG+'}path',{'d':'M25 66 H52','stroke':color,'stroke-width':'2','stroke-linecap':'round'})
    else:
        nested=safe_svg((MODULE/icon['source']).read_bytes())
        nested=copy.deepcopy(nested)
        if icon['kind']=='brand':
            # Preserve the mark's artwork and colors; a neutral plate protects contrast.
            ET.SubElement(root,'{'+SVG+'}rect',{'x':'1','y':'1','width':'78','height':'78','rx':'14','fill':icon['contrastPlate'],'stroke':'#CBD5E1','stroke-width':'1'})
            nested.attrib.update(x='12',y='12',width='56',height='56',preserveAspectRatio='xMidYMid meet')
        else:
            nested.attrib.update(x='12',y='12',width='56',height='56',stroke=color)
        root.append(nested)
    return ET.tostring(root,encoding='utf-8')

def model(theme):
    bg='#FFFFFF' if theme=='light' else '#0A1120'
    g=ET.Element('mxGraphModel',{'grid':'1','gridSize':'10','page':'1','pageScale':'1','pageWidth':'1000','pageHeight':'1180','background':bg,'adaptiveColors':'none'})
    r=ET.SubElement(g,'root');ET.SubElement(r,'mxCell',id='0');ET.SubElement(r,'mxCell',id='1',parent='0')
    return g,r

def cell(root,id,parent,style,x,y,w,h,value='',label=None):
    owner=root
    if label is not None:
        owner=ET.SubElement(root,'object',{'id':id,'label':label['en'],**{'label_'+lang:label[lang] for lang in LANGUAGES},'label_pt-br':label['pt']})
        attrs={}
    else:attrs={'id':id}
    c=ET.SubElement(owner,'mxCell',{**attrs,'parent':parent,'style':style,'vertex':'1'})
    if label is None:c.set('value',value)
    ET.SubElement(c,'mxGeometry',{'x':str(x),'y':str(y),'width':str(w),'height':str(h),'as':'geometry'})
    return c

def add_icon(root,icon,theme,presentation,x,y,id,glyph_bytes,lang='en',localized=False):
    image='data:image/svg+xml,'+base64.b64encode(glyph_bytes).decode()
    shape='shape=image;imageAspect=1;aspect=fixed;verticalLabelPosition=bottom;verticalAlign=top;image='+image+';'
    if presentation=='glyph':
        c=cell(root,id,'1',shape,x,y,80,80)
        c.set('tooltip',icon['labels'][lang]);return 80,80
    color='#7951C6' if theme=='light' else '#B69AFF'
    bg='#FFFFFF' if theme=='light' else '#16233B';line='#CED8E8' if theme=='light' else '#334864';text='#18263A' if theme=='light' else '#EDF3FF'
    cell(root,id,'1','group;connectable=1;recursiveResize=1;',x,y,200,150)
    box=cell(root,id+'-frame',id,f'rounded=1;arcSize=12;fillColor={bg};strokeColor={line};strokeWidth=1.5;shadow=0;',0,0,200,150);box.set('connectable','0')
    iconcell=cell(root,id+'-glyph',id,shape,60,10,80,80);iconcell.set('connectable','0')
    label=cell(root,id+'-label',id,f'text;html=0;whiteSpace=wrap;overflow=hidden;align=center;verticalAlign=middle;fontFamily=Arial;fontSize=14;fontStyle=1;fontColor={text};strokeColor=none;fillColor=none;',8,94,184,42,value=icon['labels'][lang],label=icon['labels'] if localized else None);label.set('connectable','0')
    rule=cell(root,id+'-rule',id,f'fillColor={color};strokeColor=none;',83,141,34,3);rule.set('connectable','0')
    return 200,150

def entries(metadata,glyphs):
    result=[]
    for icon in metadata['icons']:
        for theme in THEMES:
            for presentation in ('glyph','badge'):
                g,r=model(theme)
                w,h=add_icon(r,icon,theme,presentation,0,0,'icon-'+icon['id'],glyphs[(icon['id'],theme)],localized=True)
                title=' / '.join(dict.fromkeys(icon['labels'].values()))+f' [{presentation} · {theme}]'
                result.append({'id':icon['id']+'-'+presentation+'-'+theme,'title':title,'w':w,'h':h,'xml':encode(g),'tags':' '.join([icon['category'],icon['kind'],*icon['keywords']])})
    return result

def sample(slug,lang,theme,metadata,glyphs):
    g,r=model(theme);bg=g.get('background');text='#18263A' if theme=='light' else '#EDF3FF';muted='#526887' if theme=='light' else '#B3C2D8'
    height=740 if slug=='icon-composition' else 1180
    g.set('pageHeight',str(height))
    cell(r,'canvas','1',f'fillColor={bg};strokeColor=none;',0,0,1000,height)
    cell(r,'accent','1','fillColor=#B69AFF;strokeColor=none;',42,26,70,4)
    cell(r,'title','1',f'text;html=0;whiteSpace=wrap;fontFamily=Arial;fontSize=26;fontStyle=1;fontColor={text};align=left;strokeColor=none;fillColor=none;',40,44,920,70,'MATIOS Icons · '+SCENARIOS[slug][0][lang])
    subtitle=tr('Independent vector icons · Editable labels and containers','Iconos vectoriales independientes · Etiquetas y contenedores editables','Ícones vetoriais independentes · Rótulos e contêineres editáveis')[lang]
    cell(r,'subtitle','1',f'text;html=0;fontFamily=Arial;fontSize=17;fontColor={muted};align=left;strokeColor=none;fillColor=none;',40,120,920,40,subtitle)
    lookup={i['id']:i for i in metadata['icons']}
    for index,id in enumerate(SCENARIOS[slug][1]):
        x=80+(index%3)*320;y=220+(index//3)*205
        add_icon(r,lookup[id],theme,'badge',x,y,'item-'+str(index),glyphs[(id,theme)],lang=lang)
    if slug=='icon-composition':
        # Native reconnectable edges, separate from the vector glyphs.
        routes=((0,1,1,.5,0,.5,340,295),(1,2,1,.5,0,.5,660,295),
                (2,5,.5,1,.5,0,820,397.5),(5,4,0,.5,1,.5,660,500),
                (4,3,0,.5,1,.5,340,500))
        for j,(a,b,ex,ey,ix,iy,px,py) in enumerate(routes):
            edge=ET.SubElement(r,'mxCell',{'id':'flow-'+str(j),'parent':'1','edge':'1','source':'item-'+str(a),'target':'item-'+str(b),'value':'','style':f'edgeStyle=orthogonalEdgeStyle;rounded=1;endArrow=block;endFill=1;strokeColor={muted};strokeWidth=2;exitX={ex};exitY={ey};entryX={ix};entryY={iy};'})
            geo=ET.SubElement(edge,'mxGeometry',{'relative':'1','as':'geometry'})
            arr=ET.SubElement(geo,'Array',{'as':'points'});ET.SubElement(arr,'mxPoint',{'x':str(px),'y':str(py)})
    note=tr('Toolbox example, not a deployment prescription. Product marks retain their identity. Glyphs are embedded SVG; labels, frames and connectors are editable Draw.io objects.','Ejemplo de herramientas, no una recomendación de despliegue. Las marcas conservan su identidad. Los símbolos son SVG integrados; etiquetas, marcos y conectores son objetos editables de Draw.io.','Exemplo de ferramentas, não uma recomendação de implantação. As marcas mantêm sua identidade. Os símbolos são SVG incorporados; rótulos, molduras e conectores são objetos editáveis do Draw.io.')[lang]
    cell(r,'note','1',f'text;html=0;whiteSpace=wrap;align=left;fontFamily=Arial;fontSize=17;fontColor={muted};fillColor=none;strokeColor=none;',40,height-120,920,90,note)
    f=ET.Element('mxfile',host='app.diagrams.net',type='device');d=ET.SubElement(f,'diagram',id=f'icons-{slug}-{lang}-{theme}',name=SCENARIOS[slug][0][lang]);d.append(g)
    return ET.tostring(f,encoding='utf-8',xml_declaration=True)

def generate(destination=ROOT):
    metadata=catalog();module=destination/'src/Matios.Architecture.Kit.Icons';glyphs={}
    for icon in metadata['icons']:
        for theme in THEMES:
            data=glyph(icon,theme,metadata);glyphs[(icon['id'],theme)]=data
            write(module/f'assets/{theme}/{icon["id"]}.svg',data)
    all_entries=entries(metadata,glyphs)
    def library(path,data):
        lib=ET.Element('mxlibrary');lib.text=json.dumps(data,ensure_ascii=False,separators=(',',':'))
        write(path,ET.tostring(lib,encoding='utf-8',xml_declaration=True))
    library(module/'MATIOS_Icons.xml',all_entries)
    sections=[]
    for category,info in metadata['categories'].items():
        ids={i['id'] for i in metadata['icons'] if i['category']==category}
        selected=[e for e in all_entries if e['id'].rsplit('-',2)[0] in ids]
        assert selected,category
        library(module/f'libraries/MATIOS_Icons_{category}.xml',selected)
        title={'main':info['labels']['en'],**info['labels'],'pt-br':info['labels']['pt']}
        sections.append({'title':title,'data':selected,'tags':'MATIOS Icons '+category,'expand':False})
    title={'main':'MATIOS Icons',**{l:'MATIOS Icons' for l in (*LANGUAGES,'pt-br')}}
    config={'translateDiagrams':True,'defaultLibraries':'general;matios-icons','libraries':[{'title':{'main':'MATIOS Extensions'},'entries':[{'id':'matios-icons','title':title,'libs':sections}]}]}
    write(module/'MATIOS_Icons_Configuration.json',json.dumps(config,ensure_ascii=False,indent=2)+'\n')
    samples=[]
    for lang in LANGUAGES:
        readme=[f'# MATIOS Icons · {lang.upper()}','',f'[Icon gallery](../../../src/Matios.Architecture.Kit.Icons/gallery.html)','']
        for slug,(labels,_) in SCENARIOS.items():
            for theme in THEMES:
                path=f'samples/{lang}/icons/{slug}/{theme}/architecture.drawio'
                data=sample(slug,lang,theme,metadata,glyphs)
                write(destination/path,data);write((destination/path).with_suffix('.xml'),data)
                samples.append({'language':lang,'theme':theme,'scenario':slug,'path':path,'title':labels[lang]})
                readme.append(f'- [{labels[lang]} · {theme}]({slug}/{theme}/architecture.drawio) · [SVG]({slug}/{theme}/architecture.svg) · [PNG]({slug}/{theme}/architecture.png)')
        write(destination/f'samples/{lang}/icons/README.md','\n'.join(readme)+'\n')
    manifest={'module':'Matios.Architecture.Kit.Icons','status':'preview','distinctIcons':len(metadata['icons']),'libraryEntries':len(all_entries),'categories':len(sections),'languages':list(LANGUAGES),'themes':list(THEMES),'presentations':['glyph','badge'],'examples':samples,'sources':metadata['providers'],'counts':{kind:sum(i['kind']==kind for i in metadata['icons']) for kind in ('brand','concept','file')}}
    write(module/'manifest.json',json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
    template=(ROOT/'scripts/icons_gallery.html').read_text(encoding='utf-8')
    write(module/'gallery.html',template.replace('__CATALOG__',json.dumps(metadata,ensure_ascii=False).replace('</','<\\/')).replace('__EXAMPLES__',json.dumps(samples,ensure_ascii=False)))
    rows=['# MATIOS Icons inventory','','Counts describe distinct identities; each has glyph/badge variants in light/dark themes.','', '| Category | Icon | Kind | Source |','| --- | --- | --- | --- |']
    for i in metadata['icons']:
        rows.append(f'| {metadata["categories"][i["category"]]["labels"]["en"]} | {i["labels"]["en"]} | {i["kind"]} | '+(f'[{i["provider"]}]({i["sourceUrl"]})' if i.get('sourceUrl') else 'MATIOS original')+' |')
    write(module/'CATALOG.md','\n'.join(rows)+'\n')
    print(f'Built {len(metadata["icons"])} icons, {len(all_entries)} entries, {len(samples)} native examples.')

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--destination',type=Path,default=ROOT)
    generate(parser.parse_args().destination)
