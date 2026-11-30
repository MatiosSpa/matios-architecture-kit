"""Generate standalone Mermaid sources, themes, manifests and offline navigation."""
import argparse
import hashlib
import html
import json
from pathlib import Path

from catalog import GROUPS, LANGUAGES, SCENARIOS, native_body, tr

ROOT = Path(__file__).resolve().parents[1]
ROLES = {
    'system': ('#2563EB', '#EAF1FF', '#172B50', '#9CBFFF', 'SYSTEM|SISTEMA|SISTEMA'),
    'service': ('#7951C6', '#F1EBFC', '#302344', '#CDB5FF', 'SERVICE|SERVICIO|SERVIÇO'),
    'data': ('#008C77', '#E4F5F0', '#123A36', '#69DDC7', 'DATA|DATOS|DADOS'),
    'infra': ('#007FA5', '#E5F3F9', '#153545', '#78D5F4', 'INFRA|INFRA|INFRA'),
    'security': ('#CD4C54', '#FDECEE', '#432932', '#FFABB3', 'CONTROL|CONTROL|CONTROLE'),
    'observability': ('#C17B18', '#FFF3DB', '#3C311D', '#F3CC82', 'EVIDENCE|EVIDENCIA|EVIDÊNCIA'),
    'external': ('#64748B', '#EDF1F7', '#273346', '#C1CEDF', 'EXTERNAL|EXTERNO|EXTERNO'),
}
PALETTES = {
    'light': dict(background='#F3F6FC', surface='#FFFFFF', panel='#F7F9FD', text='#17243C', muted='#516580', border='#CBD7E8', accent='#7951C6'),
    'dark': dict(background='#0A1120', surface='#111C30', panel='#16233B', text='#EDF3FF', muted='#ABBDD5', border='#334864', accent='#B69AEF'),
}


def theme(name):
    p = PALETTES[name]
    dark = name == 'dark'
    return {
        'theme': 'base', 'look': 'classic', 'layout': 'dagre',
        'fontFamily': 'Arial, Helvetica, sans-serif', 'htmlLabels': False,
        'deterministicIds': True, 'deterministicIDSeed': 'matios-signature',
        'themeVariables': {
            'darkMode': dark, 'background': p['background'], 'fontFamily': 'Arial, Helvetica, sans-serif',
            'fontSize': '18px', 'primaryColor': '#302344' if dark else '#F1EBFC',
            'primaryTextColor': p['text'], 'primaryBorderColor': p['accent'],
            'secondaryColor': '#123A36' if dark else '#E4F5F0',
            'secondaryTextColor': p['text'], 'secondaryBorderColor': '#008C77',
            'tertiaryColor': p['panel'], 'tertiaryTextColor': p['text'],
            'tertiaryBorderColor': p['border'], 'lineColor': p['muted'],
            'textColor': p['text'], 'mainBkg': '#302344' if dark else '#F1EBFC',
            'nodeBorder': p['accent'], 'clusterBkg': p['panel'], 'clusterBorder': p['border'],
            'edgeLabelBackground': p['surface'], 'titleColor': p['text'],
            'actorBkg': '#172B50' if dark else '#EAF1FF', 'actorBorder': '#2563EB',
            'actorTextColor': p['text'], 'actorLineColor': p['muted'],
            'signalColor': p['text'], 'signalTextColor': p['text'],
            'labelBoxBkgColor': p['panel'], 'labelBoxBorderColor': p['border'],
            'labelTextColor': p['text'], 'loopTextColor': p['text'],
            'noteBkgColor': p['panel'], 'noteBorderColor': p['accent'], 'noteTextColor': p['text'],
            'activationBkgColor': '#123A36' if dark else '#E4F5F0', 'activationBorderColor': '#008C77',
            'relationColor': p['muted'], 'attributeBackgroundColorOdd': p['surface'],
            'attributeBackgroundColorEven': p['panel'],
        },
        'flowchart': {'htmlLabels': False, 'curve': 'basis', 'padding': 22, 'nodeSpacing': 42, 'wrappingWidth': 320,
                      'rankSpacing': 66, 'useMaxWidth': False},
        'sequence': {'useMaxWidth': False, 'actorFontSize': 18, 'messageFontSize': 18,
                     'noteFontSize': 18, 'width': 190, 'actorMargin': 70, 'messageMargin': 45},
        'class': {'useMaxWidth': False, 'htmlLabels': False},
        'state': {'useMaxWidth': False}, 'er': {'useMaxWidth': False, 'fontSize': 18},
        'themeCSS': '.node rect, .node polygon, .node path {filter: drop-shadow(0px 3px 2px #00000018);} '
                    '.node rect {rx: 12px; ry: 12px;} .cluster rect {rx: 16px; ry: 16px;} '
                    '.edgeLabel {font-size: 16px;} .flowchart-link {stroke-width: 2px;} '
                    '.nodeLabel {font-weight: 500;} .cluster-label {font-weight: 700;}',
    }


def flow_body(item, language, mode):
    rows = ['flowchart TB']
    t = lambda value: tr(value, language)
    for n in item['nodes']:
        kind = t('PERSON|PERSONA|PESSOA') if n['shape'] == 'person' else t(ROLES[n['role']][4])
        label = f"`{kind}\n**{t(n['label'])}**\n{t(n['detail'])}`"
        shapes = {'card': ('[', ']'), 'store': ('[(', ')]'), 'person': ('([', '])'),
                  'event': ('([', '])'), 'decision': ('{', '}')}
        left, right = shapes[n['shape']]
        rows.append(f'    {n["id"]}{left}"{label}"{right}:::{n["role"]}')
    for id, label, members in item['boundaries']:
        rows += [f'    subgraph {id}["{t(label)}"]', '        direction TB',
                 *[f'        {member}' for member in members], '    end']
    for e in item['edges']:
        arrow = '-.->' if e['kind'] in ('async', 'control') else '-->'
        rows.append(f'    {e["source"]} {arrow}|"{t(e["label"])}"| {e["target"]}')
    for role, (accent, light, dark, bright, _) in ROLES.items():
        fill = dark if mode == 'dark' else light
        stroke = bright if mode == 'dark' else accent
        rows.append(f'    classDef {role} fill:{fill},stroke:{stroke},color:{PALETTES[mode]["text"]},stroke-width:2px;')
    for i, e in enumerate(item['edges']):
        if e['kind'] == 'failure':
            rows.append(f'    linkStyle {i} stroke:{"#FFABB3" if mode == "dark" else "#B52F43"},stroke-width:2px;')
        elif e['kind'] == 'control':
            rows.append(f'    linkStyle {i} stroke:{"#CDB5FF" if mode == "dark" else "#7951C6"},stroke-width:2px;')
    return '\n'.join(rows) + '\n'


def source(item, lang, mode):
    config = theme(mode)
    config['deterministicIDSeed'] = f"matios-{item['group']}-{item['slug']}-{lang}-{mode}"
    header = '---\nconfig: ' + json.dumps(config, ensure_ascii=False, separators=(',', ':')) + '\n---\n'
    body = flow_body(item, lang, mode) if item['kind'] == 'flowchart' else native_body(item, lang)
    lines = body.splitlines()
    lines[1:1] = [f"    accTitle: MATIOS {item['group'].upper()} · {tr(item['title'], lang)}",
                  f"    accDescr: {tr(item['note'], lang)}"]
    return header + '\n'.join(lines) + '\n'


def write(root, name, text):
    p = root / name
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding='utf-8', newline='\n')


def build(root=ROOT):
    entries = []
    for mode in PALETTES:
        write(root, f'themes/matios-signature-{mode}.json', json.dumps(theme(mode), ensure_ascii=False, indent=2)+'\n')
    for number, item in enumerate(SCENARIOS, 1):
        for lang in LANGUAGES:
            for mode in PALETTES:
                path = f'samples/{lang}/{item["group"]}/{item["slug"]}/{mode}/architecture.mmd'
                content = source(item, lang, mode)
                write(root, path, content)
                entries.append(dict(id=f'{item["group"]}/{item["slug"]}/{lang}/{mode}', number=number,
                                    group=item['group'], scenario=item['slug'], kind=item['kind'],
                                    language=lang, theme=mode, path=path,
                                    title=tr(item['title'], lang), subtitle=tr(item['subtitle'], lang),
                                    note=tr(item['note'], lang),
                                    sha256=hashlib.sha256(content.encode()).hexdigest()))
    write(root, 'manifest.json', json.dumps(dict(version=1, scenarios=len(SCENARIOS), examples=entries), ensure_ascii=False, indent=2)+'\n')
    for lang in LANGUAGES:
        rows = [f'# MATIOS Mermaid · {lang.upper()}', '', '[Edition guide](../../README.md) · [Offline gallery](../../gallery.html)', '']
        for group in GROUPS:
            rows.append(f'- [{group.upper()}]({group}/README.md)')
            group_rows = [f'# MATIOS {group.upper()} · {lang.upper()}', '', '[All groups](../README.md)', '']
            for item in [x for x in SCENARIOS if x['group'] == group]:
                group_rows += [f"## {tr(item['title'], lang)}", '', tr(item['subtitle'], lang), '']
                for mode in PALETTES:
                    base = f'{item["slug"]}/{mode}/architecture'
                    group_rows += [f'### {mode.title()}', '', f'[![{tr(item["title"],lang)} · {mode}]({base}.svg)]({base}.svg)', '',
                                   f'[Mermaid]({base}.mmd) · [SVG]({base}.svg) · [PNG 3×]({base}.png)', '']
            write(root, f'samples/{lang}/{group}/README.md', '\n'.join(group_rows))
        write(root, f'samples/{lang}/README.md', '\n'.join(rows)+'\n')
    write(root, 'samples/README.md', '# Mermaid examples\n\n' + '\n'.join(f'- [{lang.upper()}]({lang}/README.md)' for lang in LANGUAGES) + '\n')
    cards = []
    for entry in entries:
        base = entry['path'].removesuffix('.mmd')
        esc = html.escape
        cards.append(f'''<article data-group="{entry['group']}" data-language="{entry['language']}" data-theme="{entry['theme']}">
<a href="{base}.svg"><img loading="lazy" src="{base}.svg" alt="{esc(entry['title'])}"/></a>
<div class="card-copy"><small>{entry['group'].upper()} · {entry['language'].upper()} · {entry['theme'].upper()}</small>
<h2>{esc(entry['title'])}</h2><p>{esc(entry['subtitle'])}</p>
<nav><a href="{base}.mmd">Mermaid source</a><a href="{base}.svg">SVG</a><a href="{base}.png">PNG 3×</a></nav></div></article>''')
    options = lambda values: ''.join(f'<option value="{x}">{x.upper()}</option>' for x in values)
    gallery = f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>MATIOS Signature · Mermaid gallery</title>
<style>
:root{{color-scheme:dark;font-family:Arial,Helvetica,sans-serif;background:#0a1120;color:#edf3ff}}
*{{box-sizing:border-box}}body{{margin:0}}header,main{{max-width:1360px;margin:auto;padding:40px}}
header{{border-top:5px solid #b69aef}}.eyebrow,small{{color:#b69aef;letter-spacing:2px;font-weight:bold}}
h1{{font-size:clamp(32px,5vw,58px);margin:18px 0}}header p{{color:#abbdD5;max-width:740px;line-height:1.6}}
a{{color:#bba7f5}}.filters{{display:flex;gap:20px;flex-wrap:wrap;margin-top:28px}}label{{display:grid;gap:8px;font-size:14px}}
select,input{{padding:12px;border-radius:10px;border:1px solid #334864;background:#16233b;color:#edf3ff;font:inherit}}
#grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(310px,1fr));gap:26px}}
article{{background:#111c30;border:1px solid #334864;border-radius:18px;overflow:hidden;box-shadow:0 12px 35px #0003}}
article[hidden]{{display:none}}img{{width:100%;height:330px;object-fit:contain;background:#0a1120}}
.card-copy{{padding:24px}}h2{{font-size:22px}}article p{{color:#abbdD5;line-height:1.5;min-height:45px}}
nav{{display:flex;gap:16px;flex-wrap:wrap}}#count{{margin:0 0 22px;color:#abbdD5}}@media(max-width:600px){{header,main{{padding:24px}}}}
</style></head><body><header><span class="eyebrow">MATIOS / ARCHITECTURE KIT</span><h1>Signature. Written as code.</h1>
<p>23 architecture scenarios. Three languages. Light and dark. Browse the exported diagrams offline and open their editable Mermaid sources.</p>
<a href="README.md">Edition guide</a> · <a href="docs/compatibility.md">Compatibility</a>
<div class="filters"><label>Group<select id="group"><option value="">All groups</option>{options(GROUPS)}</select></label>
<label>Language<select id="language">{options(LANGUAGES)}</select></label>
<label>Theme<select id="theme">{options(('dark','light'))}</select></label>
<label>Search<input id="search" type="search" placeholder="Title or topic"></label></div></header>
<main><p id="count" role="status" aria-live="polite"></p><div id="grid">{''.join(cards)}</div></main>
<script>
const fields=['group','language','theme','search'].map(id=>document.getElementById(id));
function filter(){{const [group,language,theme,search]=fields.map(x=>x.value.toLowerCase());let count=0;
for(const card of document.querySelectorAll('article')){{const show=(!group||card.dataset.group===group)&&card.dataset.language===language&&card.dataset.theme===theme&&card.textContent.toLowerCase().includes(search);card.hidden=!show;if(show)count++;}}
document.getElementById('count').textContent=count+' diagrams';}}
fields.forEach(field=>field.addEventListener('input',filter));filter();
</script></body></html>'''
    write(root, 'gallery.html', gallery)
    return entries


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, default=ROOT)
    args = parser.parse_args()
    entries = build(args.output)
    print(f'Generated {len(entries)} Mermaid sources across {len(SCENARIOS)} scenarios.')
