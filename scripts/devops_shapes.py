"""Native DevOps architecture vocabulary in MATIOS Signature."""
import xml.etree.ElementTree as ET
from build_uml import SIGNATURE, encode, tr
from data_shapes import DataGraph

DEFINITIONS = [
    ('developer', tr('Developer', 'Desarrollador', 'Desenvolvedor'), 'system', 'person'),
    ('repository', tr('Source repository', 'Repositorio fuente', 'Repositório fonte'), 'data', 'git'),
    ('pull-request', tr('Pull request', 'Solicitud de cambios', 'Solicitação de alterações'), 'system', 'git'),
    ('reviewer', tr('Code reviewer', 'Revisor de código', 'Revisor de código'), 'system', 'person'),
    ('check-gate', tr('Required checks', 'Controles requeridos', 'Verificações obrigatórias'), 'service', 'check'),
    ('merge-queue', tr('Merge queue', 'Cola de integración', 'Fila de integração'), 'infrastructure', 'queue'),
    ('workflow', tr('Workflow definition', 'Definición de flujo', 'Definição do fluxo'), 'data', 'pipeline'),
    ('runner', tr('Isolated runner', 'Ejecutor aislado', 'Executor isolado'), 'infrastructure', 'server'),
    ('test-suite', tr('Test suite', 'Conjunto de pruebas', 'Conjunto de testes'), 'service', 'check'),
    ('report', tr('Test evidence', 'Evidencia de pruebas', 'Evidência de testes'), 'data', 'log'),
    ('dependency', tr('Dependency source', 'Fuente de dependencias', 'Origem de dependências'), 'data', 'package'),
    ('lockfile', tr('Dependency lock', 'Bloqueo de dependencias', 'Bloqueio de dependências'), 'data', 'lock'),
    ('scanner', tr('Supply chain scan', 'Análisis de suministro', 'Análise de suprimentos'), 'service', 'search'),
    ('policy', tr('Policy gate', 'Control de política', 'Controle de política'), 'service', 'shield'),
    ('artifact', tr('Immutable artifact', 'Artefacto inmutable', 'Artefato imutável'), 'data', 'package'),
    ('registry', tr('Artifact registry', 'Registro de artefactos', 'Registro de artefatos'), 'data', 'layers'),
    ('cache', tr('Build cache', 'Caché de construcción', 'Cache de compilação'), 'infrastructure', 'disk'),
    ('build-job', tr('Build job', 'Trabajo de construcción', 'Trabalho de compilação'), 'service', 'pipeline'),
    ('sbom', tr('Software inventory', 'Inventario de software', 'Inventário de software'), 'data', 'log'),
    ('provenance', tr('Build provenance', 'Procedencia de construcción', 'Proveniência da compilação'), 'data', 'certificate'),
    ('signer', tr('Attestation signer', 'Firmante de evidencia', 'Assinante de evidência'), 'service', 'key'),
    ('verifier', tr('Artifact verifier', 'Verificador de artefactos', 'Verificador de artefatos'), 'service', 'shield'),
    ('issuer', tr('OIDC issuer', 'Emisor OIDC', 'Emissor OIDC'), 'infrastructure', 'key'),
    ('trust-policy', tr('Identity trust policy', 'Política de confianza', 'Política de confiança'), 'data', 'policy'),
    ('credential', tr('Short-lived credential', 'Credencial temporal', 'Credencial temporária'), 'data', 'clock'),
    ('deployer', tr('Deployment executor', 'Ejecutor de despliegue', 'Executor de implantação'), 'service', 'pipeline'),
    ('iac-plan', tr('Infrastructure plan', 'Plan de infraestructura', 'Plano de infraestrutura'), 'data', 'log'),
    ('state-store', tr('Infrastructure state', 'Estado de infraestructura', 'Estado de infraestrutura'), 'data', 'database'),
    ('state-lock', tr('State lock', 'Bloqueo de estado', 'Bloqueio de estado'), 'infrastructure', 'lock'),
    ('approver', tr('Release approver', 'Aprobador de entrega', 'Aprovador da entrega'), 'system', 'person'),
    ('runtime', tr('Runtime environment', 'Entorno de ejecución', 'Ambiente de execução'), 'infrastructure', 'server'),
    ('desired-state', tr('Desired state', 'Estado deseado', 'Estado desejado'), 'data', 'git'),
    ('reconciler', tr('GitOps reconciler', 'Reconciliador GitOps', 'Reconciliador GitOps'), 'service', 'recovery'),
    ('drift-detector', tr('Drift observation', 'Observación de desvíos', 'Observação de desvios'), 'service', 'search'),
    ('router', tr('Traffic router', 'Enrutador de tráfico', 'Roteador de tráfego'), 'infrastructure', 'balance'),
    ('candidate', tr('Candidate revision', 'Revisión candidata', 'Revisão candidata'), 'service', 'package'),
    ('stable', tr('Stable revision', 'Revisión estable', 'Revisão estável'), 'service', 'package'),
    ('analysis', tr('Release analysis', 'Análisis de entrega', 'Análise da entrega'), 'service', 'meter'),
    ('metrics', tr('Rollout telemetry', 'Telemetría de despliegue', 'Telemetria de implantação'), 'data', 'rank'),
    ('rollback', tr('Rollback decision', 'Decisión de reversión', 'Decisão de reversão'), 'exception', 'recovery'),
    ('release-record', tr('Release record', 'Registro de entrega', 'Registro de entrega'), 'data', 'certificate'),
    ('flag', tr('Feature flag', 'Bandera funcional', 'Sinalizador de recurso'), 'service', 'flag'),
    ('cohort', tr('Release cohort', 'Cohorte de entrega', 'Grupo de entrega'), 'system', 'person'),
    ('migration', tr('Schema migration', 'Migración de esquema', 'Migração de esquema'), 'service', 'database'),
    ('backfill', tr('Data backfill', 'Carga de datos histórica', 'Preenchimento histórico'), 'service', 'pipeline'),
    ('schema-check', tr('Schema compatibility', 'Compatibilidad de esquema', 'Compatibilidade do esquema'), 'service', 'check'),
    ('cleanup', tr('Environment cleanup', 'Limpieza de entorno', 'Limpeza de ambiente'), 'service', 'recovery'),
    ('ttl', tr('Lifetime policy', 'Política de vigencia', 'Política de duração'), 'note', 'clock'),
    ('preview', tr('Preview endpoint', 'Acceso de previsualización', 'Acesso de prévia'), 'system', 'gateway'),
    ('incident', tr('Incident record', 'Registro de incidente', 'Registro de incidente'), 'exception', 'log'),
    ('runbook', tr('Recovery runbook', 'Guía de recuperación', 'Guia de recuperação'), 'data', 'log'),
    ('alert', tr('Release alert', 'Alerta de entrega', 'Alerta de entrega'), 'exception', 'radar'),
    ('recovery', tr('Recovery executor', 'Ejecutor de recuperación', 'Executor de recuperação'), 'service', 'recovery'),
    ('smoke-check', tr('Smoke test', 'Prueba básica', 'Teste básico'), 'service', 'check'),
    ('quarantine', tr('Blocked delivery', 'Entrega bloqueada', 'Entrega bloqueada'), 'exception', 'lock'),

]
BOUNDARIES = {
    'source-scope': tr('Source control boundary','Límite de control de código','Limite de controle de código'),
    'ci-scope': tr('Untrusted CI boundary','Límite de CI no confiable','Limite de CI não confiável'),
    'build-scope': tr('Build isolation','Aislamiento de construcción','Isolamento de compilação'),
    'env-scope': tr('Environment boundary','Límite de entorno','Limite do ambiente'),
    'rollout-scope': tr('Rollout scope','Ámbito de despliegue','Escopo de implantação'),
    'iac-scope': tr('Infrastructure workspace','Espacio de infraestructura','Espaço de infraestrutura'),
}
SHAPES={k:(label,380,210) for k,label,_,_ in DEFINITIONS}
SHAPES.update({k:(label,920,500) for k,label in BOUNDARIES.items()})
ROLES={k:(role,glyph) for k,_,role,glyph in DEFINITIONS}
EDGES={
 'commit':(tr('Versioned change','Cambio versionado','Alteração versionada'),'endArrow=block;endFill=1;','data'),
 'trigger':(tr('Execution trigger','Inicio de ejecución','Início de execução'),'endArrow=block;endFill=1;','system'),
 'read':(tr('Read / fetch','Lectura / descarga','Leitura / obtenção'),'endArrow=open;dashed=1;dashPattern=5 4;','infrastructure'),
 'artifact':(tr('Artifact transfer','Transferencia de artefacto','Transferência de artefato'),'endArrow=block;endFill=1;strokeWidth=3;','data'),
 'evidence':(tr('Evidence / observation','Evidencia / observación','Evidência / observação'),'endArrow=open;dashed=1;dashPattern=3 3;','note'),
 'control':(tr('Control / policy','Control / política','Controle / política'),'endArrow=block;dashed=1;dashPattern=7 4;','service'),
 'approved':(tr('Approved transition','Transición aprobada','Transição aprovada'),'endArrow=block;endFill=1;strokeWidth=3;','data'),
 'rejected':(tr('Rejected / paused','Rechazado / pausado','Rejeitado / pausado'),'endArrow=block;dashed=1;dashPattern=8 3;','exception'),
 'deploy':(tr('Deployment action','Acción de despliegue','Ação de implantação'),'endArrow=block;endFill=1;','service'),
 'reconcile':(tr('Reconcile state','Reconciliar estado','Reconciliar estado'),'endArrow=open;strokeWidth=3;dashed=1;dashPattern=6 4;','infrastructure'),
 'traffic':(tr('Application traffic','Tráfico de aplicación','Tráfego da aplicação'),'endArrow=block;endFill=1;strokeWidth=3;','system'),
 'rollback':(tr('Recovery action','Acción de recuperación','Ação de recuperação'),'endArrow=open;strokeWidth=3;dashed=1;dashPattern=7 4;','exception'),
 'credential':(tr('Scoped credential','Credencial acotada','Credencial limitada'),'endArrow=open;dashed=1;dashPattern=3 3;','data'),
}

class DevOpsGraph(DataGraph):
    def cell(self, ident, label, style, parent="1", **flags):
        if "umlKind" in flags:
            flags["devopsKind"] = flags.pop("umlKind")
        return super().cell(ident, label, style, parent, **flags)

    def edge(self, ident, source, target, kind="trigger", label="", points=None, parent="1", extra=""):
        _, marker, role = EDGES[kind]
        color = SIGNATURE[role][3 if self.theme == "dark" else 0]
        cell = self.cell(ident, label, f"html=0;whiteSpace=wrap;labelWidth=180;fontFamily=Arial;fontSize=18;"
                         f"fontColor={self.ink};strokeColor={color};strokeWidth=2;labelBackgroundColor={self.bg};"
                         f"edgeStyle=orthogonalEdgeStyle;rounded=1;arcSize=12;{marker}{extra}",
                         parent, edge="1", devopsKind=kind)
        if source: cell.set("source", source)
        if target: cell.set("target", target)
        geom = ET.SubElement(cell, "mxGeometry", relative="1", **{"as": "geometry"})
        if points:
            if source and target:
                array = ET.SubElement(geom, "Array", **{"as": "points"})
                for x, y in points: ET.SubElement(array, "mxPoint", x=str(x), y=str(y))
            else:
                for (x,y), name in zip((points[0],points[-1]), ("sourcePoint","targetPoint")):
                    ET.SubElement(geom,"mxPoint",x=str(x),y=str(y),**{"as":name})
        return ident

    def node(self, kind, ident, label, x, y, w=None, h=None, parent="1", detail=""):
        caption, default_w, default_h = SHAPES[kind]; w=w or default_w; h=h or default_h
        role = "infrastructure" if kind in BOUNDARIES else ROLES[kind][0]
        accent,pale,dark,bright = SIGNATURE[role]
        color=bright if self.theme=="dark" else accent; tint=dark if self.theme=="dark" else pale
        if kind in BOUNDARIES:
            self.vertex(ident,"",x,y,w,h,f"rounded=1;arcSize=4;fillColor=none;strokeColor={color};"
                        "dashed=1;dashPattern=8 5;container=1;collapsible=0;",parent,kind)
            self.ornament(ident+"-tab",12,12,6,72,color,ident,"rounded=1;")
            self.text(ident+"-heading",label,30,16,w-52,36,22,ident,f"fontStyle=1;fontColor={color};")
            self.text(ident+"-type",caption,30,60,w-52,44,18,ident,f"fontColor={self.muted};")
        else:
            self.vertex(ident,"",x,y,w,h,f"rounded=1;arcSize=8;strokeColor={color};container=1;collapsible=0;",parent,kind)
            self.ornament(ident+"-rail",0,12,5,h-24,color,ident,"rounded=1;")
            self.ornament(ident+"-depth",19,19,50,50,color,ident,"rounded=1;arcSize=20;opacity=35;")
            self.ornament(ident+"-badge",16,15,50,50,tint,ident,f"rounded=1;arcSize=20;strokeColor={color};strokeWidth=1;")
            self.glyph(ident+"-glyph",ROLES[kind][1],24,23,34,color,ident)
            self.text(ident+"-type",caption,80,18,w-98,52,18,ident,f"fontColor={color};fontStyle=1;")
            self.text(ident+"-name",label,20,82,w-40,52,22,ident,"fontStyle=1;")
            if detail: self.text(ident+"-detail",detail,20,145,w-40,h-156,18,ident,f"fontColor={self.muted};")
            self.ornament(ident+"-foot",w-64,h-7,42,3,color,ident)
        return ident

    def glyph(self, ident, symbol, x, y, size, color, parent):
        if symbol not in {'git','flag'}:
            return super().glyph(ident,symbol,x,y,size,color,parent)
        stencil=ET.Element('shape',w='40',h='40',aspect='fixed',strokewidth='inherit')
        ET.SubElement(stencil,'background');fg=ET.SubElement(stencil,'foreground')
        ET.SubElement(fg,'strokewidth',width='2')
        if symbol=='git':
            lines=[[(10,10),(10,30)],[(10,23),(28,15),(28,10)]]
            for a,b in ((10,6),(10,32),(28,6)):
                ET.SubElement(fg,'ellipse',x=str(a-4),y=str(b-4),w='8',h='8');ET.SubElement(fg,'stroke')
        else:
            lines=[[(8,36),(8,4),(33,4),(27,13),(33,22),(8,22)]]
        for points in lines:
            path=ET.SubElement(fg,'path')
            for i,(a,b) in enumerate(points):ET.SubElement(path,'move' if i==0 else 'line',x=str(a),y=str(b))
            ET.SubElement(fg,'stroke')
        return self.ornament(ident,x,y,size,size,'none',parent,f'shape=stencil({encode(stencil)});strokeColor={color};strokeWidth=2;')
