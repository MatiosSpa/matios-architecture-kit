"""Vendor-neutral network symbols, front elevations, rack layouts and links."""
from build_uml import tr

CATEGORIES={
    'topology':tr('Topology symbols','Símbolos de topología','Símbolos de topologia'),
    'fronts':tr('Detailed equipment fronts','Frentes detallados','Frentes detalhados'),
    'rack':tr('Racks and rack equipment','Racks y equipos de rack','Racks e equipamentos'),
    'links':tr('Physical and logical links','Enlaces físicos y lógicos','Enlaces físicos e lógicos'),
}

DEVICES={}
for key,en,es,pt,icon,count in [
    ('switch24','24-port switch','Switch de 24 puertos','Switch de 24 portas','switch',24),
    ('switch48','48-port switch','Switch de 48 puertos','Switch de 48 portas','switch',48),
    ('poe-switch','PoE access switch','Switch de acceso PoE','Switch de acesso PoE','switch',24),
    ('core-switch','Core switch','Switch central','Switch central','core',0),
    ('router','Router','Enrutador','Roteador','router',0),
    ('firewall','Firewall','Cortafuegos','Firewall','firewall',0),
    ('access-point','Wireless access point','Punto de acceso Wi-Fi','Ponto de acesso Wi-Fi','ap',0),
    ('wireless-controller','Wireless controller','Controlador Wi-Fi','Controlador Wi-Fi','controller',0),
    ('wan','WAN / Internet','WAN / Internet','WAN / Internet','wan',0),
    ('workstation','Workstation','Estación de trabajo','Estação de trabalho','workstation',0),
    ('ip-phone','IP phone','Teléfono IP','Telefone IP','phone',0),
    ('ip-camera','IP camera','Cámara IP','Câmera IP','camera',0),
]:
    DEVICES[key]={'category':'topology','title':tr(en,es,pt),'icon':icon,'capacity':count,'width':240,'height':190}

for key,en,es,pt,kind,ports,uplinks in [
    ('switch24-front','Switch · 24 copper + 4 uplinks','Switch · 24 cobre + 4 enlaces','Switch · 24 cobre + 4 enlaces','switch',24,4),
    ('switch48-front','Switch · 48 copper + 4 uplinks','Switch · 48 cobre + 4 enlaces','Switch · 48 cobre + 4 enlaces','switch',48,4),
    ('patch24-front','24-port patch panel','Panel de parcheo de 24 puertos','Patch panel de 24 portas','patch',24,0),
    ('patch48-front','48-port patch panel','Panel de parcheo de 48 puertos','Patch panel de 48 portas','patch',48,0),
    ('fiber12-front','12-position duplex fiber panel','Panel de fibra dúplex de 12 posiciones','Painel de fibra duplex de 12 posições','fiber',12,0),
    ('router-front','Router · 8 interfaces','Enrutador · 8 interfaces','Roteador · 8 interfaces','router',8,0),
    ('firewall-front','Firewall · 8 interfaces','Cortafuegos · 8 interfaces','Firewall · 8 interfaces','firewall',8,0),
]:
    DEVICES[key]={'category':'fronts','title':tr(en,es,pt),'face':kind,'ports':ports,'uplinks':uplinks,'width':1160,'height':230 if ports==48 else 190 if uplinks else 160}

for units in (12,24,42):
    DEVICES[f'rack{units}']={'category':'rack','title':tr(f'{units}U rack',f'Rack de {units}U',f'Rack de {units}U'),'units':units,'width':1160,'height':132+units*96}
for key,en,es,pt,kind,ports,uplinks,units in [
    ('rack-switch24','Rack switch · 24 ports','Switch de rack · 24 puertos','Switch de rack · 24 portas','switch',24,4,1),
    ('rack-switch48','Rack switch · 48 ports','Switch de rack · 48 puertos','Switch de rack · 48 portas','switch',48,4,1),
    ('rack-patch24','Rack patch panel · 24 ports','Panel de rack · 24 puertos','Patch panel · 24 portas','patch',24,0,1),
    ('rack-patch48','Rack patch panel · 48 ports','Panel de rack · 48 puertos','Patch panel · 48 portas','patch',48,0,1),
    ('cable-manager','Horizontal cable manager','Organizador horizontal','Organizador horizontal','manager',0,0,1),
    ('pdu8','PDU · 8 outlets','PDU · 8 tomas','PDU · 8 tomadas','pdu',8,0,1),
    ('blank1u','1U blanking panel','Panel ciego de 1U','Painel cego de 1U','blank',0,0,1),
    ('ups2u','2U UPS','UPS de 2U','UPS de 2U','ups',2,0,2),
]:
    DEVICES[key]={'category':'rack','title':tr(en,es,pt),'face':kind,'ports':ports,'uplinks':uplinks,'rackUnits':units,'width':1000,'height':units*96}

LINKS={
    'copper':{'title':tr('Copper Ethernet','Ethernet de cobre','Ethernet de cobre'),'accent':'blue','style':'strokeWidth=2;'},
    'fiber':{'title':tr('Fiber link','Enlace de fibra','Enlace de fibra'),'accent':'purple','style':'strokeWidth=3;'},
    'wireless':{'title':tr('Wireless association','Asociación inalámbrica','Associação sem fio'),'accent':'cyan','style':'strokeWidth=2;dashed=1;dashPattern=2 5;'},
    'trunk':{'title':tr('Logical VLAN trunk','Troncal VLAN lógica','Tronco VLAN lógico'),'accent':'teal','style':'strokeWidth=2;dashed=1;dashPattern=10 4;'},
    'management':{'title':tr('Management relationship','Relación de gestión','Relação de gestão'),'accent':'slate','style':'strokeWidth=2;dashed=1;dashPattern=4 4;'},
    'power':{'title':tr('Power connection','Conexión de energía','Conexão de energia'),'accent':'amber','style':'strokeWidth=3;'},
}

SCENARIOS={
    'office-network':tr('Office network','Red de oficina','Rede de escritório'),
    'campus-network':tr('Campus network','Red de campus','Rede de campus'),
    'wireless-access':tr('Wireless access and management','Acceso inalámbrico y gestión','Acesso sem fio e gestão'),
    'topology-symbols':tr('Topology symbol collection','Colección de símbolos de topología','Coleção de símbolos de topologia'),
    'copper-fronts':tr('Switches and patch panels','Switches y paneles de parcheo','Switches e patch panels'),
    'fiber-and-edge':tr('Fiber and edge equipment','Fibra y equipos de borde','Fibra e equipamentos de borda'),
    'port-to-port':tr('Port-to-port patching','Parcheo de puerto a puerto','Conexão de porta a porta'),
    'rack12-layout':tr('12U office rack','Rack de oficina de 12U','Rack de escritório de 12U'),
    'rack24-layout':tr('24U distribution rack','Rack de distribución de 24U','Rack de distribuição de 24U'),
    'rack42-layout':tr('42U equipment rack','Rack de equipos de 42U','Rack de equipamentos de 42U'),
}

RACK_LAYOUTS={
    12:[('rack-patch24',11),('cable-manager',10),('rack-switch24',9),('blank1u',8),('pdu8',3),('ups2u',1)],
    24:[('blank1u',23),('rack-patch48',20),('cable-manager',19),('rack-switch48',18),('pdu8',5),('ups2u',1)],
    42:[('blank1u',40),('rack-patch24',36),('cable-manager',35),('rack-switch24',34),('rack-patch48',32),('cable-manager',31),('rack-switch48',30),('pdu8',4),('ups2u',1)],
}
