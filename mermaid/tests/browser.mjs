/** Exercise the offline gallery and check exported SVG text bounds in Chromium. */
import assert from 'node:assert/strict';
import { readFile } from 'node:fs/promises';
import { fileURLToPath, pathToFileURL } from 'node:url';
import path from 'node:path';
import puppeteer from 'puppeteer';
import { renderMermaid } from '@mermaid-js/mermaid-cli';

const root = path.resolve(fileURLToPath(new URL('../', import.meta.url)));
const manifest = JSON.parse(await readFile(path.join(root, 'manifest.json'), 'utf8'));
const browser = await puppeteer.launch({ headless: true, args: process.env.CI ? ['--no-sandbox'] : [] });
try {
  const page = await browser.newPage();
  await page.goto(pathToFileURL(path.join(root, 'gallery.html')).href);
  let combinations = 0;
  for (const group of ['', ...new Set(manifest.examples.map(e => e.group))]) {
    for (const language of ['en', 'es', 'pt']) {
      for (const theme of ['light', 'dark']) {
        await page.select('#group', group);
        await page.select('#language', language);
        await page.select('#theme', theme);
        const visible = await page.$$eval('article:not([hidden])', nodes => nodes.length);
        assert.equal(visible, manifest.examples.filter(e => (!group || e.group === group) && e.language === language && e.theme === theme).length);
        combinations++;
      }
    }
  }
  await page.type('#search', 'nonexistent-search-result');
  assert.equal(await page.$$eval('article:not([hidden])', nodes => nodes.length), 0);
  await page.$eval('#search', input => { input.value = ''; input.dispatchEvent(new Event('input')); });
  await page.setViewport({ width: 390, height: 844 });
  assert.equal(await page.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth), true);
  await page.setViewport({ width: 1800, height: 1200 });
  let checked = 0;
  for (const entry of manifest.examples) {
    const svg = await readFile(path.join(root, entry.path.replace(/mmd$/, 'svg')), 'utf8');
    await page.setContent('<body style="margin:0">' + svg + '</body>');
    const outside = await page.evaluate(() => {
      const board = document.querySelector('svg').getBoundingClientRect();
      return [...document.querySelectorAll('text')].filter(node => {
        if (!node.textContent.trim()) return false;
        const rect = node.getBoundingClientRect();
        return rect.width && (rect.left < board.left - 2 || rect.right > board.right + 2 || rect.top < board.top - 2 || rect.bottom > board.bottom + 2);
      }).map(node => node.textContent);
    });
    assert.deepEqual(outside, [], entry.id + ' has clipped text');
    checked++;
  }
  // Validate all five native grammars through the installed official renderer,
  // without replacing any shipped image or relying on a public editor session.
  const representatives = new Map();
  for (const entry of manifest.examples) if (!representatives.has(entry.kind)) representatives.set(entry.kind, entry);
  for (const entry of representatives.values()) {
    const input = await readFile(path.join(root, entry.path), 'utf8');
    const output = await renderMermaid(browser, input, 'svg', { fontEmbed: false, svgId: 'grammar-check', mermaidConfig: { securityLevel: 'strict' } });
    assert.ok(new TextDecoder().decode(output.data).includes('<svg'));
  }
  console.log(JSON.stringify({ gallery_combinations: combinations, empty_search: 'passed', mobile_width: 390,
    svg_text_bounds: checked, native_grammars: representatives.size, browser: await browser.version() }, null, 2));
} finally { await browser.close(); }
