"""Build vendor-neutral network equipment with native ports and rack containment."""
import argparse
import json
from pathlib import Path
import xml.etree.ElementTree as ET
from build_blocks import Graph, ACCENTS
from build_uml import encode, write
from network_catalog import CATEGORIES, DEVICES, LINKS, RACK_LAYOUTS, SCENARIOS, tr

ROOT=Path(__file__).resolve().parents[1]
MODULE=ROOT/'src/Matios.Architecture.Kit.Network'
LANGUAGES=('en','es','pt')
THEMES=('light','dark')
UNIT=96


class NetworkGraph(Graph):
    def __init__(self,theme,language='en',localized=False,width=1320,height=1240):
        super().__init__(theme,language,localized,width,height)
        self.devices={}
        self.rack_occupancy={}

    def accent(self,name):return ACCENTS[name][int(self.dark)]

    def mark(self,id,**attrs):
        node=next(n for n in self.root if n.get('id')==id)
        if node.tag=='mxCell':
            index=list(self.root).index(node)
            obj=ET.Element('object',{'id':id,'label':node.attrib.pop('value','')})
            node.attrib.pop('id');self.root.remove(node);obj.append(node);self.root.insert(index,obj);node=obj
        node.attrib.update({key:str(value) for key,value in attrs.items()})

    def stroke(self,id,parent,points,color,width=2,arrow=False):
        e=ET.SubElement(self.root,'mxCell',{'id':id,'parent':parent,'edge':'1','connectable':'0',
            'style':f'edgeStyle=none;rounded=0;startArrow=none;endArrow={"block" if arrow else "none"};endFill=1;strokeColor={color};strokeWidth={width};'})
        geo=ET.SubElement(e,'mxGeometry',{'relative':'1','as':'geometry'})
        ET.SubElement(geo,'mxPoint',{'x':str(points[0][0]),'y':str(points[0][1]),'as':'sourcePoint'})
        ET.SubElement(geo,'mxPoint',{'x':str(points[-1][0]),'y':str(points[-1][1]),'as':'targetPoint'})
        if len(points)>2:
            arr=ET.SubElement(geo,'Array',{'as':'points'})
            for x,y in points[1:-1]:ET.SubElement(arr,'mxPoint',{'x':str(x),'y':str(y)})

    def ellipse(self,id,parent,x,y,w,h,fill,stroke):
        return self.cell(id,parent,x,y,w,h,f'ellipse;fillColor={fill};strokeColor={stroke};strokeWidth=2;')

    def port(self,id,parent,x,y,w,h,number,kind='copper',small=False):
        color=self.accent('purple' if kind=='fiber' else 'amber' if kind=='power' else 'blue')
        size=12 if small else 18
        self.cell(id,parent,x,y,w,h,f'rounded=0;fillColor={self.bg};strokeColor={color};strokeWidth=1.5;fontFamily=Arial;fontSize={size};fontStyle=1;fontColor={self.text};align=center;verticalAlign=middle;spacing=0;',str(number),True)
        self.mark(id,networkRole='port',portKind=kind,portNumber=number)

    def symbol(self,spec,id):
        color=self.accent('rose' if spec['icon']=='firewall' else 'cyan' if spec['icon'] in ('router','wan','ap','controller') else 'blue')
        self.box(id+'-shadow',id,4,5,240,190,self.tint,'none')
        self.box(id+'-frame',id,0,0,240,190)
        self.box(id+'-rail',id,0,18,5,152,color,'none',False)
        icon=spec['icon']
        if icon in ('switch','core','controller'):
            self.box(id+'-chassis',id,36,38,168,58,self.tint,color)
            self.box(id+'-top',id,43,28,154,15,self.tint,color,False)
            for index in range(6):
                self.box(id+'-socket-'+str(index),id,48+index*23,61,16,20,self.bg,color,False)
            if icon=='core':
                self.stroke(id+'-cross-a',id,[(91,14),(141,14)],color,2,True)
                self.stroke(id+'-cross-b',id,[(145,108),(95,108)],color,2,True)
            else:self.label(id+'-capacity',id,54,5,132,24,'PoE' if 'PoE' in spec['title']['en'] else str(spec.get('capacity') or 'CTRL'),18,color,True,'center')
        elif icon=='router':
            self.ellipse(id+'-disc',id,76,16,88,88,self.tint,color)
            for index,pts in enumerate([[(120,58),(120,28)],[(122,60),(154,60)],[(120,64),(120,94)],[(116,60),(86,60)]]):
                self.stroke(id+'-direction-'+str(index),id,pts,color,3,True)
        elif icon=='firewall':
            for row in range(3):
                for column in range(3):self.box(id+f'-brick-{row}-{column}',id,43+column*50+(12 if row%2 else 0),25+row*27,44,22,self.tint,color,False)
        elif icon=='ap':
            self.ellipse(id+'-disc',id,67,25,106,76,self.tint,color)
            for index,radius in enumerate((50,34,18)):
                self.ellipse(id+'-wave-'+str(index),id,120-radius/2,40-radius/2,radius,radius,'none',color)
            self.box(id+'-mask',id,90,40,60,30,self.tint,'none',False)
            self.ellipse(id+'-led',id,115,71,10,10,color,'none')
        elif icon=='wan':
            self.cell(id+'-cloud',id,49,20,142,90,f'shape=cloud;fillColor={self.tint};strokeColor={color};strokeWidth=2;')
        elif icon=='workstation':
            self.box(id+'-screen',id,62,21,116,72,self.tint,color,False)
            self.box(id+'-stand',id,112,93,16,15,color,'none',False)
            self.box(id+'-base',id,90,108,60,4,color,'none',False)
        elif icon=='phone':
            self.box(id+'-phone',id,73,21,95,85,self.tint,color)
            self.box(id+'-receiver',id,79,27,20,70,color,'none')
            self.box(id+'-display',id,108,31,45,20,self.bg,color,False)
            for n in range(6):self.box(id+'-key-'+str(n),id,110+(n%3)*15,62+(n//3)*20,9,10,color,'none',False)
        elif icon=='camera':
            self.box(id+'-body',id,66,27,106,52,self.tint,color)
            self.cell(id+'-lens',id,172,33,26,40,f'triangle;direction=west;fillColor={color};strokeColor=none;')
            self.stroke(id+'-mount',id,[(112,79),(112,101),(83,101)],color,4)
        self.label(id+'-title',id,14,119,212,52,spec['title'],20,self.text,True,'center')
        self.box(id+'-accent',id,180,179,38,3,color,'none',False)

    def face(self,spec,id):
        width,height=spec['width'],spec['height'];compact='rackUnits' in spec;kind=spec['face']
        color=self.accent('teal' if kind=='patch' else 'purple' if kind=='fiber' else 'rose' if kind=='firewall' else 'amber' if kind in ('pdu','ups') else 'cyan')
        self.box(id+'-chassis',id,0,0,width,height,self.surface,self.line)
        self.box(id+'-band',id,22,4,width-44,3,color,'none',False)
        for side,xx in [('left',9),('right',width-17)]:
            for index,yy in enumerate((height*.26,height*.74)):self.ellipse(id+f'-mount-{side}-{index}',id,xx,yy,8,8,self.bg,self.line)
        self.label(id+'-title',id,28,height-32 if kind=='switch' and not compact else 8,width-220,26,spec['title'],18,color,True)
        self.label(id+'-identity',id,width-136,8,108,24,'MATIOS',18,self.muted,True,'right')
        if kind=='manager':
            self.box(id+'-trough',id,40,42,width-80,32,self.bg,self.line,False)
            for i in range(16):self.box(id+'-finger-'+str(i),id,56+i*57,38,9,43,self.tint,self.line,False)
            return
        if kind=='blank':
            self.label(id+'-blank',id,32,43,width-64,34,tr('Reserved space','Espacio reservado','Espaço reservado'),18,self.muted,False,'center');return
        if kind=='ups':
            self.box(id+'-display',id,48,62,180,77,self.bg,color)
            self.label(id+'-status',id,64,78,148,42,tr('UPS status','Estado UPS','Estado UPS'),18,color,True,'center')
            for n in range(12):self.box(id+'-vent-'+str(n),id,286+n*32,64,12,75,self.bg,self.line,False)
            for n in range(2):self.port(id+'-power-'+str(n+1),id,760+n*92,84,65,52,n+1,'power')
            return
        if kind=='pdu':
            self.port(id+'-input',id,38,45,74,34,'IN','power',True)
            for n in range(8):self.port(id+f'-port-{n+1:02}',id,166+n*100,43,64,40,n+1,'power')
            return
        if kind=='fiber':
            for n in range(12):
                xx=40+n*90
                self.label(id+'-position-'+str(n+1),id,xx,46,76,26,f'{n+1:02}',18,color,True,'center')
                self.port(id+f'-port-{n+1:02}A',id,xx,84,34,42,'A','fiber')
                self.port(id+f'-port-{n+1:02}B',id,xx+40,84,34,42,'B','fiber')
                for side in ('A','B'):self.mark(id+f'-port-{n+1:02}'+side,portNumber=f'{n+1:02}'+side)
            return
        count=spec['ports'];cols=min(count,24);rows=2 if count==48 else 1
        if compact:
            start,pitch,pw,ph=40,32,25,20
            ys=[58] if rows==1 else [39,68]
        else:
            start,pitch,pw,ph=(40,38,31,42) if count>=24 else (50,112,86,48)
            ys=[76] if rows==1 else [67,145]
        for n in range(count):
            xx=start+(n%cols)*pitch;yy=ys[n//cols]
            self.port(id+f'-port-{n+1:02}',id,xx,yy,pw,ph,f'{n+1:02}','copper',compact)
            if not compact:self.box(id+'-contact-'+str(n),id,xx+6,yy+ph-5,pw-12,3,color,'none',False)
        for n in range(spec.get('uplinks',0)):
            xx=(828 if compact else 1002)+(n%2)*(74 if compact else 66)
            yy=(40 if compact else 66)+(n//2)*(31 if compact else 64)
            self.port(id+'-uplink-'+str(n+1),id,xx,yy,55 if compact else 58,22 if compact else 44,'S'+str(n+1),'fiber',compact)

    def rack(self,spec,id):
        units=spec['units'];w,h=spec['width'],spec['height'];self.rack_occupancy[id]=set()
        self.cell(id+'-frame',id,0,0,w,h,f'swimlane;startSize=64;collapsible=0;container=0;rounded=1;arcSize=5;fillColor={self.tint};swimlaneFillColor={self.bg};strokeColor={self.line};strokeWidth=3;',connectable=False)
        self.label(id+'-title',id,40,13,w-80,42,spec['title'],26,self.accent('purple'),True)
        self.box(id+'-rail-left',id,64,80,12,units*UNIT+8,self.tint,self.line,False)
        self.box(id+'-rail-right',id,1084,80,12,units*UNIT+8,self.tint,self.line,False)
        for n in range(units):
            yy=84+n*UNIT
            self.box(id+'-slot-'+str(units-n),id,80,yy,1000,UNIT,self.tint if n%2 else self.surface,self.line,False)
            self.label(id+'-unit-'+str(units-n),id,14,yy,44,UNIT,str(units-n),18,self.muted,True,'center')
        self.label(id+'-caption',id,80,h-38,1000,28,tr('U1 at bottom · schematic elevation','U1 abajo · elevación esquemática','U1 embaixo · elevação esquemática'),18,self.muted,False,'center')

    def device(self,kind,id,x,y,parent='1'):
        spec=DEVICES[kind];w,h=spec['width'],spec['height']
        root=self.group(id,parent,x,y,w,h)
        if 'units' in spec:root.set('style','group;container=1;dropTarget=1;recursiveResize=0;')
        self.mark(id,networkRole='device',networkKind=kind,**({'rackUnits':spec['rackUnits']} if 'rackUnits' in spec else {}))
        self.devices[id]=kind
        if 'units' in spec:self.rack(spec,id)
        elif 'face' in spec:self.face(spec,id)
        else:self.symbol(spec,id)
        return id

    def mount(self,rack_id,kind,id,bottom_unit):
        rack_units=DEVICES[self.devices[rack_id]]['units'];size=DEVICES[kind]['rackUnits']
        slots=set(range(bottom_unit,bottom_unit+size))
        if bottom_unit<1 or bottom_unit+size-1>rack_units:raise ValueError('Equipment exceeds rack capacity')
        if slots & self.rack_occupancy[rack_id]:raise ValueError('Equipment overlaps an occupied rack unit')
        self.rack_occupancy[rack_id].update(slots)
        self.device(kind,id,80,84+(rack_units-bottom_unit-size+1)*UNIT,rack_id)
        self.mark(id,bottomU=bottom_unit)

    def cable(self,kind,id,source=None,target=None,label=None,points=None,anchors=''):
        spec=LINKS[kind];value=label or spec['title'];owner=self.root
        attrs={'id':id}
        if self.localized:
            owner=ET.SubElement(self.root,'object',{'id':id,'label':value['en'],**{'label_'+l:value[l] for l in LANGUAGES},'label_pt-br':value['pt'],'networkRole':'link','linkKind':kind});attrs={}
        e=ET.SubElement(owner,'mxCell',{**attrs,'parent':'1','edge':'1','style':f'edgeStyle=orthogonalEdgeStyle;rounded=1;startArrow=none;endArrow=none;fontFamily=Arial;fontSize=18;fontColor={self.text};labelBackgroundColor={self.bg};strokeColor={self.accent(spec["accent"])};'+spec['style']+anchors})
        if not self.localized:e.set('value',value[self.language]);self.mark(id,networkRole='link',linkKind=kind)
        if source:e.set('source',source)
        if target:e.set('target',target)
        geo=ET.SubElement(e,'mxGeometry',{'relative':'1','as':'geometry'})
        if source is None:ET.SubElement(geo,'mxPoint',{'x':'20','y':'45','as':'sourcePoint'})
        if target is None:ET.SubElement(geo,'mxPoint',{'x':'360','y':'105','as':'targetPoint'})
        arr=ET.SubElement(geo,'Array',{'as':'points'})
        for x,y in points or [(190,45),(190,105)]:ET.SubElement(arr,'mxPoint',{'x':str(x),'y':str(y)})


def entries():
    result=[]
    for kind,spec in DEVICES.items():
        for theme in THEMES:
            g=NetworkGraph(theme,localized=True);g.device(kind,'device',0,0)
            result.append({'id':f'network-{kind}-{theme}','title':' / '.join(dict.fromkeys(spec['title'].values()))+f' [{theme}]','w':spec['width']+4,'h':spec['height']+5,'xml':encode(g.model),'tags':spec['category']+' '+kind})
    for kind,spec in LINKS.items():
        for theme in THEMES:
            g=NetworkGraph(theme,localized=True);g.cable(kind,'link')
            result.append({'id':f'network-link-{kind}-{theme}','title':' / '.join(dict.fromkeys(spec['title'].values()))+f' [{theme}]','w':400,'h':150,'xml':encode(g.model),'tags':'links '+kind})
    return result


def sample(slug,lang,theme):
    height=1600 if slug=='topology-symbols' else 1240
    if slug.startswith('rack'):
        units=int(slug.split('-')[0][4:]);height=DEVICES['rack'+str(units)]['height']+340
    if slug=='copper-fronts':height=1420
    g=NetworkGraph(theme,lang,width=1320,height=height)
    g.box('canvas','1',0,0,1320,height,g.bg,'none',False)
    g.box('page-accent','1',44,28,72,4,g.accent('purple'),'none',False)
    g.label('page-title','1',42,50,1236,60,SCENARIOS[slug],30,g.text,True)
    g.label('page-subtitle','1',42,118,1236,38,tr('MATIOS Network · Native equipment and editable connections','MATIOS Network · Equipos nativos y conexiones editables','MATIOS Network · Equipamentos nativos e conexões editáveis'),20,g.muted)
    vertical='exitX=0.5;exitY=1;entryX=0.5;entryY=0;'
    horizontal='exitX=1;exitY=0.5;entryX=0;entryY=0.5;'
    if slug=='topology-symbols':
        kinds=[k for k,v in DEVICES.items() if v['category']=='topology']
        for n,kind in enumerate(kinds):g.device(kind,'symbol-'+kind,90+(n%3)*440,220+(n//3)*250)
        for n,kind in enumerate(LINKS):
            xx,yy=60+(n%3)*430,1270+(n//3)*150
            g.cable(kind,'legend-'+kind,points=[(xx+180,yy),(xx+180,yy+50)])
            geo=g.root[-1].find('mxCell/mxGeometry')
            geo.find("mxPoint[@as='sourcePoint']").attrib.update(x=str(xx),y=str(yy))
            geo.find("mxPoint[@as='targetPoint']").attrib.update(x=str(xx+340),y=str(yy+50))
    elif slug in ('copper-fronts','fiber-and-edge'):
        kinds=['switch24-front','switch48-front','patch24-front','patch48-front'] if slug=='copper-fronts' else ['fiber12-front','router-front','firewall-front']
        yy=240
        for n,kind in enumerate(kinds):
            g.device(kind,'front-'+str(n),80,yy);yy+=DEVICES[kind]['height']+95
    elif slug=='port-to-port':
        g.device('patch24-front','patch',80,240);g.device('switch24-front','switch',80,640)
        for n in (1,6,12,18,24):
            xx=80+40+(n-1)*38+15.5
            g.cable('copper','patch-cable-'+str(n),f'patch-port-{n:02}',f'switch-port-{n:02}',tr(f'P{n:02} → S{n:02}'),[(xx,520)],vertical)
        g.device('router','edge',540,950)
        g.cable('fiber','uplink','switch-uplink-3','edge',tr('S3 · selected transceiver','S3 · transceptor elegido','S3 · transceptor escolhido'),[(1111,880),(660,880)],vertical)
    elif slug.startswith('rack'):
        g.device('rack'+str(units),'rack',80,220)
        for index,(kind,unit) in enumerate(RACK_LAYOUTS[units]):g.mount('rack',kind,'mounted-'+str(index),unit)
    elif slug=='office-network':
        for kind,id,x,y in [('wan','wan',70,230),('router','router',540,230),('firewall','firewall',1010,230),('switch24','switch',540,620),('access-point','ap',70,970),('workstation','client',540,970),('ip-phone','phone',1010,970)]:g.device(kind,id,x,y)
        g.cable('copper','wan-edge','wan','router',tr('WAN handoff','Entrega WAN','Entrega WAN'),[(420,325)],horizontal)
        g.cable('copper','edge-fw','router','firewall',tr('Edge','Borde','Borda'),[(900,325)],horizontal)
        g.cable('copper','fw-access','firewall','switch',tr('LAN'),[(1130,540),(660,540)],vertical)
        for id in ('ap','client','phone'):g.cable('copper','access-'+id,'switch',id,tr('Ethernet'),[(660,880),(190 if id=='ap' else 1130 if id=='phone' else 660,880)],vertical)
    elif slug=='campus-network':
        for kind,id,x,y in [('router','router',540,210),('core-switch','core',540,510),('switch24','building-a',70,890),('switch48','building-b',1010,890)]:g.device(kind,id,x,y)
        g.cable('copper','edge-core','router','core',tr('Routed edge','Borde enrutado','Borda roteada'),[(660,450)],vertical)
        for id,xx in [('building-a',190),('building-b',1130)]:g.cable('fiber','core-'+id,'core',id,tr('Inter-building fiber','Fibra entre edificios','Fibra entre prédios'),[(660,780),(xx,780)],vertical)
        g.cable('trunk','logical-trunk','building-a','building-b',tr('Logical VLAN scope','Ámbito VLAN lógico','Escopo VLAN lógico'),[(430,1130),(890,1130)],'exitX=1;exitY=1;entryX=0;entryY=1;')
    elif slug=='wireless-access':
        for kind,id,x,y in [('wireless-controller','controller',70,220),('poe-switch','poe',540,220),('access-point','ap-a',70,620),('access-point','ap-b',1010,620),('workstation','client-a',70,960),('ip-camera','client-b',1010,960)]:g.device(kind,id,x,y)
        g.cable('management','control','controller','ap-a',tr('Management','Gestión','Gestão'),[(40,510)],'exitX=0;exitY=0.5;entryX=0;entryY=0.5;')
        for id,xx in [('ap-a',190),('ap-b',1130)]:g.cable('copper','poe-'+id,'poe',id,tr('Ethernet + PoE'),[(660,510),(xx,510)],vertical)
        for a,b,xx in [('ap-a','client-a',190),('ap-b','client-b',1130)]:g.cable('wireless','radio-'+b,a,b,tr('Wi-Fi'),[(xx,890)],vertical)
    note=tr('Schematic examples · Edit equipment labels, ports and link media to match your inventory.','Ejemplos esquemáticos · Ajusta equipos, puertos y medios a tu inventario.','Exemplos esquemáticos · Ajuste equipamentos, portas e meios ao seu inventário.')
    if slug.startswith('rack'):note=tr('Rack elevation only · U1 at bottom · Check occupied units after moving equipment.','Elevación de rack · U1 abajo · Revisa las unidades ocupadas al mover equipos.','Elevação de rack · U1 embaixo · Revise as unidades ocupadas ao mover equipamentos.')
    g.label('page-note','1',44,height-60,1232,48,note,18,g.muted)
    f=ET.Element('mxfile',host='app.diagrams.net',type='device');ET.SubElement(f,'diagram',id=f'network-{slug}-{lang}-{theme}',name=SCENARIOS[slug][lang]).append(g.model)
    return ET.tostring(f,encoding='utf-8',xml_declaration=True)


def generate(destination=ROOT):
    module=destination/'src/Matios.Architecture.Kit.Network';all_entries=entries()
    lib=ET.Element('mxlibrary');lib.text=json.dumps(all_entries,ensure_ascii=False,separators=(',',':'))
    write(module/'MATIOS_Network.xml',ET.tostring(lib,encoding='utf-8',xml_declaration=True))
    sections=[]
    for category,title in CATEGORIES.items():
        selected=[e for e in all_entries if e['tags'].split()[0]==category]
        sections.append({'title':{'main':title['en'],**title,'pt-br':title['pt']},'data':selected,'tags':'MATIOS Network '+category,'expand':False})
    config={'translateDiagrams':True,'defaultLibraries':'general;matios-network','libraries':[{'title':{'main':'MATIOS Extensions'},'entries':[{'id':'matios-network','title':{'main':'MATIOS Network',**{l:'MATIOS Network' for l in (*LANGUAGES,'pt-br')}},'libs':sections}]}]}
    write(module/'MATIOS_Network_Configuration.json',json.dumps(config,ensure_ascii=False,indent=2)+'\n')
    examples=[]
    for language in LANGUAGES:
        lines=[f'# MATIOS Network · {language.upper()}','', '[Gallery](../../../src/Matios.Architecture.Kit.Network/gallery.html) · [Guide](../../../src/Matios.Architecture.Kit.Network/README.md)','']
        for slug,title in SCENARIOS.items():
            for theme in THEMES:
                path=f'samples/{language}/network/{slug}/{theme}/architecture.drawio';data=sample(slug,language,theme)
                write(destination/path,data);write((destination/path).with_suffix('.xml'),data)
                examples.append({'path':path,'language':language,'theme':theme,'scenario':slug,'title':title[language]})
                lines.append(f'- [{title[language]} · {theme}]({slug}/{theme}/architecture.drawio) · [SVG]({slug}/{theme}/architecture.svg) · [PNG]({slug}/{theme}/architecture.png)')
        write(destination/f'samples/{language}/network/README.md','\n'.join(lines)+'\n')
    manifest={'module':'Matios.Architecture.Kit.Network','status':'preview','devices':DEVICES,'links':LINKS,'categories':CATEGORIES,'deviceCount':len(DEVICES),'linkCount':len(LINKS),'entries':len(all_entries),'languages':list(LANGUAGES),'themes':list(THEMES),'examples':examples,'scenarios':SCENARIOS,'rackUnitCanvasSize':UNIT,'rackLayouts':RACK_LAYOUTS}
    write(module/'manifest.json',json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
    template=(ROOT/'scripts/network_gallery.html').read_text(encoding='utf-8')
    write(module/'gallery.html',template.replace('__MANIFEST__',json.dumps(manifest,ensure_ascii=False).replace('</','<\\/')))
    print(f'Built {len(DEVICES)} devices, {len(LINKS)} links, {len(all_entries)} entries and {len(examples)} examples.')


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--destination',type=Path,default=ROOT)
    generate(p.parse_args().destination)
