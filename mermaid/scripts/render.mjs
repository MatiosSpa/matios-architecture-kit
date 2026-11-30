/** Render with the pinned official Mermaid CLI, then frame the untouched graph. */
import { readFile, writeFile, mkdir, mkdtemp, copyFile, rm } from 'node:fs/promises';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { createHash } from 'node:crypto';
import puppeteer from 'puppeteer';
import { renderMermaid } from '@mermaid-js/mermaid-cli';

const edition = path.resolve(fileURLToPath(new URL('../', import.meta.url)));
const sha = data => createHash('sha256').update(data).digest('hex');
const manifest = JSON.parse(await readFile(path.join(edition, 'manifest.json'), 'utf8'));
const argv = process.argv.slice(2);
let selection = null;
if (argv.length) {
  if (argv.length !== 2 || argv[0] !== '--match') throw new Error('Usage: node scripts/render.mjs [--match regex]');
  selection = new RegExp(argv[1]);
}
const entries = manifest.examples.filter(entry => !selection || selection.test(entry.id));
if (!entries.length) throw new Error('No examples matched');
const stageRoot = path.resolve(edition, '.render-staging');
await mkdir(stageRoot, { recursive: true });
const staging = await mkdtemp(path.join(stageRoot, 'run-'));
const browser = await puppeteer.launch({ headless: true, args: process.env.CI ? ['--no-sandbox'] : [] });
const palette = {
  light: { background: '#F3F6FC', surface: '#FFFFFF', panel: '#F7F9FD', text: '#17243C', muted: '#516580', border: '#CBD7E8', accent: '#7951C6', green: '#008C77' },
  dark: { background: '#0A1120', surface: '#111C30', panel: '#16233B', text: '#EDF3FF', muted: '#ABBDD5', border: '#334864', accent: '#B69AEF', green: '#69DDC7' },
};
const reports = [];
try {
  const browserVersion = await browser.version();
  for (const [index, entry] of entries.entries()) {
    const sourcePath = path.resolve(edition, entry.path);
    if (!sourcePath.startsWith(path.resolve(edition, 'samples') + path.sep)) throw new Error('Source outside sample tree');
    const source = await readFile(sourcePath, 'utf8');
    if (sha(source) !== entry.sha256) throw new Error(`Regenerate stale manifest: ${entry.path}`);
    const id = 'matios-' + entry.id.replaceAll('/', '-');
    const result = await renderMermaid(browser, source, 'svg', {
      fontEmbed: false, svgId: id, backgroundColor: palette[entry.theme].background,
      viewport: { width: 1600, height: 1000, deviceScaleFactor: 1 },
      mermaidConfig: { securityLevel: 'strict', startOnLoad: false },
    });
    const raw = new TextDecoder().decode(result.data);
    if (raw.includes('<foreignObject') || raw.includes('Syntax error in text')) throw new Error(`Nonportable or invalid SVG: ${entry.id}`);
    const page = await browser.newPage();
    try {
      await page.setContent('<!doctype html><html><head><meta charset="utf-8"></head><body style="margin:0"></body></html>');
      const framed = await page.evaluate(({ raw, entry, p }) => {
        const ns = 'http://www.w3.org/2000/svg';
        const doc = new DOMParser().parseFromString(raw, 'image/svg+xml');
        if (doc.querySelector('parsererror')) throw new Error('Invalid source SVG');
        const graph = document.importNode(doc.documentElement, true);
        const box = graph.viewBox.baseVal;
        const graphWidth = Math.ceil(box.width), graphHeight = Math.ceil(box.height);
        if (!graphWidth || !graphHeight) throw new Error('Empty graph');
        const width = Math.max(1000, graphWidth + 112);
        const canvas = document.createElement('canvas').getContext('2d');
        function wrap(text, size, maxWidth, weight = 400) {
          canvas.font = `${weight} ${size}px Arial`;
          const lines = []; let current = '';
          for (const word of text.split(/\s+/)) {
            const candidate = current ? current + ' ' + word : word;
            if (current && canvas.measureText(candidate).width > maxWidth) { lines.push(current); current = word; }
            else current = candidate;
          }
          if (current) lines.push(current);
          return lines;
        }
        const titleLines = wrap(entry.title, 34, width - 112, 700);
        const subtitleLines = wrap(entry.subtitle, 17, width - 112);
        const graphY = 106 + titleLines.length * 42 + subtitleLines.length * 24 + 32;
        const noteLines = wrap(entry.note, 17, width - 156);
        const noteY = graphY + graphHeight + 42;
        const noteHeight = 66 + noteLines.length * 25;
        const height = noteY + noteHeight + 64;
        const svg = document.createElementNS(ns, 'svg');
        function el(tag, attrs, parent = svg) {
          const e = document.createElementNS(ns, tag);
          for (const [key, value] of Object.entries(attrs)) e.setAttribute(key, String(value));
          parent.append(e); return e;
        }
        Object.entries({ xmlns: ns, width, height, viewBox: `0 0 ${width} ${height}`, role: 'img', 'aria-labelledby': 'board-title board-description' })
          .forEach(([key, value]) => svg.setAttribute(key, String(value)));
        el('title', { id: 'board-title' }).textContent = `MATIOS ${entry.group.toUpperCase()} · ${entry.title}`;
        el('desc', { id: 'board-description' }).textContent = entry.note;
        const defs = el('defs', {});
        const grad = el('linearGradient', { id: 'signature-rail', x1: '0%', y1: '0%', x2: '100%', y2: '0%' }, defs);
        el('stop', { offset: '0%', 'stop-color': p.accent }, grad);
        el('stop', { offset: '100%', 'stop-color': p.green }, grad);
        el('rect', { width, height, fill: p.background });
        el('rect', { x: 20, y: 20, width: width - 40, height: height - 40, rx: 24, fill: p.surface, stroke: p.border });
        el('rect', { x: 54, y: 45, width: 108, height: 5, rx: 2.5, fill: 'url(#signature-rail)' });
        function text(value, x, y, size, fill, weight = 400) {
          const e = el('text', { x, y, 'font-family': 'Arial, Helvetica, sans-serif', 'font-size': size, fill, 'font-weight': weight });
          e.textContent = value; return e;
        }
        text('MATIOS / ' + entry.group.toUpperCase(), 54, 82, 14, p.accent, 700).setAttribute('letter-spacing', '2');
        const modeNames = { en: { dark: 'DARK', light: 'LIGHT' }, es: { dark: 'OSCURO', light: 'CLARO' }, pt: { dark: 'ESCURO', light: 'CLARO' } };
        el('rect', { x: width - 240, y: 57, width: 186, height: 34, rx: 17, fill: p.panel, stroke: p.border });
        text(`${entry.language.toUpperCase()} / ${modeNames[entry.language][entry.theme]} / ${String(entry.number).padStart(2, '0')}`, width - 222, 79, 13, p.muted, 700);
        titleLines.forEach((line, i) => text(line, 54, 130 + i * 42, 34, p.text, 700));
        subtitleLines.forEach((line, i) => text(line, 54, 130 + titleLines.length * 42 + i * 24, 17, p.muted));
        graph.setAttribute('x', String((width - graphWidth) / 2));
        graph.setAttribute('y', String(graphY));
        graph.setAttribute('width', String(graphWidth)); graph.setAttribute('height', String(graphHeight));
        graph.style.maxWidth = 'none'; graph.style.backgroundColor = p.surface;
        svg.append(graph);
        el('rect', { x: 54, y: noteY, width: width - 108, height: noteHeight, rx: 14, fill: p.panel, stroke: p.border });
        el('rect', { x: 54, y: noteY + 16, width: 4, height: noteHeight - 32, rx: 2, fill: p.accent });
        const noteTitle = { en: 'DESIGN CONTRACT', es: 'CONTRATO DE DISEÑO', pt: 'CONTRATO DE PROJETO' };
        text(noteTitle[entry.language], 78, noteY + 31, 12, p.accent, 700).setAttribute('letter-spacing', '1.5');
        noteLines.forEach((line, i) => text(line, 78, noteY + 60 + i * 25, 17, p.text));
        text('MATIOS SIGNATURE', 54, height - 32, 11, p.muted, 700).setAttribute('letter-spacing', '2');
        const footer = text(entry.kind + ' / ' + entry.scenario, width - 54, height - 32, 11, p.muted);
        footer.setAttribute('text-anchor', 'end');
        document.body.append(svg);
        return { svg: new XMLSerializer().serializeToString(svg), width, height,
                 graphWidth, graphHeight, textCount: graph.querySelectorAll('text').length };
      }, { raw, entry, p: palette[entry.theme] });
      if (framed.textCount < 5) throw new Error(`Missing text: ${entry.id}`);
      await page.setViewport({ width: framed.width, height: framed.height, deviceScaleFactor: 3 });
      await page.evaluate(() => document.fonts.ready);
      const png = await page.screenshot({ type: 'png', clip: { x: 0, y: 0, width: framed.width, height: framed.height } });
      const base = entry.path.replace(/\.mmd$/, '');
      const target = path.resolve(staging, base);
      if (!target.startsWith(staging + path.sep)) throw new Error('Output outside staging directory');
      await mkdir(path.dirname(target), { recursive: true });
      await writeFile(target + '.svg', framed.svg + '\n', 'utf8');
      await writeFile(target + '.png', png);
      reports.push({ id: entry.id, source_sha256: entry.sha256, svg_sha256: sha(framed.svg + '\n'),
        png_sha256: sha(png), width: framed.width, height: framed.height, png_scale: 3, text_count: framed.textCount });
      console.log(`[${index + 1}/${entries.length}] ${entry.id} · ${framed.width} × ${framed.height} · PNG 3x`);
    } finally { await page.close(); }
  }
  // All selected exports passed before any existing preview is replaced.
  for (const entry of entries) {
    for (const extension of ['svg', 'png']) {
      const relative = entry.path.replace(/mmd$/, extension);
      await copyFile(path.join(staging, relative), path.join(edition, relative));
    }
  }
  const report = { renderer: '@mermaid-js/mermaid-cli 12.2.0', mermaid: '12.4.0', browser: browserVersion, examples: reports };
  if (!selection) await writeFile(path.join(edition, 'render-report.json'), JSON.stringify(report, null, 2) + '\n');
  else await writeFile(path.join(stageRoot, 'selected-render-report.json'), JSON.stringify(report, null, 2) + '\n');
  console.log(`Validated and exported ${entries.length} diagrams (${entries.length * 2} images).`);
  if (!staging.startsWith(stageRoot + path.sep)) throw new Error('Unsafe staging cleanup target');
  await rm(staging, { recursive: true });
} finally { await browser.close(); }
