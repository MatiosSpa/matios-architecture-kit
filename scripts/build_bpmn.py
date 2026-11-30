"""Build the optional MATIOS BPMN library, native examples and offline gallery."""
import argparse
import html
import json
from pathlib import Path
import xml.etree.ElementTree as ET

from build_uml import LANGUAGES, THEMES, encode, write, tr, validate_signature_output
from bpmn_shapes import BpmnGraph, SHAPES, EVENTS, EDGES
from bpmn_samples import TITLES, VIEWS, BUILDERS

ROOT=Path(__file__).resolve().parents[1]
MODULE=ROOT/"src/Matios.Architecture.Kit.BPMN"


def library_entries():
    entries=[]
    for theme in THEMES:
        for kind,(label,w,h) in SHAPES.items():
            g=BpmnGraph(theme=theme,localized=True)
            captioned=kind in EVENTS or kind.startswith(("gateway-","data-"))
            offset=max(0,(240-w)/2) if captioned else 0
            g.node(kind,"bpmn-"+kind,label,offset,0)
            entries.append({"id":f"bpmn-{kind}-{theme}","title":" / ".join(dict.fromkeys(label.values()))+f" [{theme}]",
                            "w":max(w,240)+6 if captioned else w+6,"h":h+96 if captioned else h+6,"xml":encode(g.model)})
        for kind,(label,_) in EDGES.items():
            g=BpmnGraph(theme=theme,localized=True)
            g.edge("bpmn-"+kind,None,None,kind,points=[(20,35),(300,35)])
            entries.append({"id":f"bpmn-{kind}-{theme}","title":" / ".join(dict.fromkeys(label.values()))+f" [{theme}]",
                            "w":320,"h":70,"xml":encode(g.model)})
    return entries


def sample(slug,lang,theme):
    g=BpmnGraph(lang,theme)
    g.ornament("signature-canvas",0,0,1000,1800,g.bg,"1")
    g.ornament("signature-rule",40,12,64,4,"#7951C6","1")
    g.text("title","MATIOS BPMN · "+TITLES[slug][lang],40,28,920,70,28,extra="fontStyle=1;")
    g.text("subtitle",tr("Order management · Native editable example","Gestión de pedidos · Ejemplo nativo editable",
                         "Gestão de pedidos · Exemplo nativo editável"),40,105,920,40,20)
    BUILDERS[slug](g)
    bottom=max(float(c.find("mxGeometry").get("y",0))+float(c.find("mxGeometry").get("height",0))
               for c in g.root.findall("mxCell") if c.get("parent")=="1" and c.get("vertex")=="1" and c.get("id")!="signature-canvas")
    g.get("signature-canvas").find("mxGeometry").set("height",str(bottom+30))
    file=ET.Element("mxfile",host="app.diagrams.net",version="28.0.4",type="device")
    page=ET.SubElement(file,"diagram",id=f"bpmn-{slug}-{lang}-{theme}",name=TITLES[slug][lang])
    # Keep the authored palette independent of the editor appearance.
    g.model.set("adaptiveColors", "none")
    page.append(g.model)
    return ET.tostring(file,encoding="utf-8",xml_declaration=True)


def generate(destination=ROOT):
    workspace = destination
    destination = workspace / "src/Matios.Architecture.Kit.BPMN"
    entries=library_entries()
    library=ET.Element("mxlibrary",tags="MATIOS BPMN process collaboration choreography conversation workflow")
    library.text=json.dumps(entries,ensure_ascii=False,separators=(",",":"))
    write(destination/"MATIOS_BPMN.xml",ET.tostring(library,encoding="utf-8",xml_declaration=True))
    titles={"main":"MATIOS BPMN",**{l:"MATIOS BPMN" for l in (*LANGUAGES,"pt-br")}}
    cfg={"translateDiagrams":True,"defaultLibraries":"general;matios-bpmn","libraries":[{
        "title":{"main":"MATIOS Extensions",**{l:"MATIOS Extensions" for l in (*LANGUAGES,"pt-br")}},
        "entries":[{"id":"matios-bpmn","title":titles,"libs":[{"title":titles,"data":entries,"tags":"MATIOS BPMN","expand":True}]}]}]}
    write(destination/"MATIOS_BPMN_Configuration.json",json.dumps(cfg,ensure_ascii=False,indent=2)+"\n")
    index=[]
    for lang in LANGUAGES:
        for theme in THEMES:
            for slug in TITLES:
                relative=f"../../samples/{lang}/bpmn/{slug}/{theme}/architecture.drawio"
                data=sample(slug,lang,theme)
                write(destination/relative,data);write((destination/relative).with_suffix(".xml"),data)
                index.append({"type":slug,"view":VIEWS[slug],"language":lang,"theme":theme,"path":relative,"title":TITLES[slug][lang]})
    manifest={"module":"Matios.Architecture.Kit.BPMN","status":"preview","notation":"BPMN 2.0.2 drawing notation",
              "visualStyle":"MATIOS Signature","libraryEntries":len(entries),"shapeKinds":len(SHAPES),"eventKinds":len(EVENTS),
              "relationshipKinds":len(EDGES),"views":sorted(set(VIEWS.values())),"scenarios":len(TITLES),
              "languages":list(LANGUAGES),"themes":list(THEMES),"examples":index}
    write(destination/"manifest.json",json.dumps(manifest,ensure_ascii=False,indent=2)+"\n")
    for lang in LANGUAGES:
        lines=[f"# MATIOS BPMN · {lang.upper()}","","[Offline gallery](../../../src/Matios.Architecture.Kit.BPMN/gallery.html) · [Module guide](../../../src/Matios.Architecture.Kit.BPMN/README.md)","",
               "Open DRAWIO or XML in diagrams.net. SVG and PNG are previews.",""]
        for item in (i for i in index if i["language"]==lang):
            prefix=item["path"].split(f"samples/{lang}/bpmn/")[1].removesuffix(".drawio")
            lines += [f"## {item['title']} · {item['theme']}","",f"[![{item['title']}]({prefix}.svg)]({prefix}.svg)","",
                      " · ".join(f"[{ext.upper()}]({prefix}.{ext})" for ext in ("drawio","xml","svg","png")),""]
        write(workspace/f"samples/{lang}/bpmn/README.md","\n".join(lines))
    catalog=["# BPMN palette inventory","",f"{len(SHAPES)} shape kinds and {len(EDGES)} connector kinds, each in light and dark themes.","",
             "## Event context matrix","","| Kind | Context | Trigger |","| --- | --- | --- |"]
    catalog += [f"| {k} | {c} | {t} |" for k,(c,t,_) in EVENTS.items()]
    catalog += ["","## Activities, participants and artifacts","","| Kind | Label |","| --- | --- |"]
    catalog += [f"| {k} | {label['en']} |" for k,(label,_,_) in SHAPES.items() if k not in EVENTS]
    catalog += ["","## Connectors","","| Kind | Label |","| --- | --- |"]
    catalog += [f"| {k} | {label['en']} |" for k,(label,_) in EDGES.items()]
    write(destination/"CATALOG.md","\n".join(catalog)+"\n")
    cards=[]
    for item in index:
        prefix=item["path"].removesuffix(".drawio"); title=html.escape(item["title"])
        cards.append(f'<article data-language="{item["language"]}" data-theme="{item["theme"]}" data-view="{item["view"]}">'
                     f'<h2>{title}</h2><p>{item["language"].upper()} · {item["theme"]} · {item["view"]}</p>'
                     f'<a href="{prefix}.svg"><img loading="lazy" src="{prefix}.svg" alt="{title}"></a><p>'
                     +' · '.join(f'<a href="{prefix}.{ext}">{ext.upper()}</a>' for ext in ("drawio","xml","svg","png"))+'</p></article>')
    gallery='''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width">
<title>MATIOS BPMN — native examples</title><style>
body{margin:0;background:#151f2f;color:#eef6ff;font:18px Arial,sans-serif}header,main{max-width:1100px;margin:auto;padding:28px}
a{color:#c3aff1}article{margin:30px 0;padding:24px;border:1px solid #40516a;border-left:5px solid #7951c6;border-radius:12px;background:#202d40;box-shadow:4px 6px 0 #0b1220}
img{display:block;width:100%;height:auto}h1{font-size:38px}h2{font-size:26px}select{font:inherit;padding:8px;background:#202d40;color:#eef6ff;border:1px solid #8293ad;margin:8px}label{display:inline-block}article[hidden]{display:none}
</style><header><p>MATIOS SIGNATURE</p><h1>MATIOS BPMN</h1>
<p>4 views · 16 scenarios · 96 editable examples · EN / ES / PT · light / dark</p>
<p>Open DRAWIO in diagrams.net via File → Open from → Device. Click a preview for full-size SVG.</p>
<p><a href="README.md">Module guide</a> · <a href="CATALOG.md">Palette inventory</a></p>
<label>Language <select id="language"><option value="">All</option><option>en</option><option>es</option><option>pt</option></select></label>
<label>Theme <select id="theme"><option value="">All</option><option>light</option><option>dark</option></select></label>
<label>View <select id="view"><option value="">All</option><option>process</option><option>collaboration</option><option>choreography</option><option>conversation</option></select></label>
<p id="count">96 examples</p></header><main>'''+''.join(cards)+'''</main><script>
const filters = ['language', 'theme', 'view'].map(id => document.getElementById(id));
function filterExamples() {
  let visible = 0;
  document.querySelectorAll('article').forEach(card => {
    card.hidden = filters.some(filter => filter.value && card.dataset[filter.id] !== filter.value);
    if (!card.hidden) visible += 1;
  });
  document.getElementById('count').textContent = visible + (visible === 1 ? ' example' : ' examples');
}
filters.forEach(filter => filter.addEventListener('change', filterExamples));
</script></html>'''
    write(destination/"gallery.html",gallery)
    return manifest


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output",type=Path,default=ROOT,help="Output workspace root (contains src and samples)")
    parser.add_argument("--export",metavar="DRAWIO_EXE")
    parser.add_argument("--language",choices=LANGUAGES)
    parser.add_argument("--theme",choices=THEMES)
    parser.add_argument("--sample",choices=tuple(TITLES))
    args=parser.parse_args(); manifest=generate(args.output)
    if args.export:
        from export_drawio import export
        paths=[args.output/"src/Matios.Architecture.Kit.BPMN"/i["path"] for i in manifest["examples"] if (not args.language or i["language"]==args.language)
               and (not args.theme or i["theme"]==args.theme) and (not args.sample or i["type"]==args.sample)]
        # Small batches avoid Windows Electron capture exhaustion on large collections.
        for start in range(0,len(paths),16):
            export(args.export,paths[start:start+16],png_border=0,validate_output=validate_signature_output)
    print(f"BPMN: {len(SHAPES)} shapes, {len(EVENTS)} events, {len(EDGES)} connectors; {len(manifest['examples'])} examples.")


if __name__=="__main__":
    main()
