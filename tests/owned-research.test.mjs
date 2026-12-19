import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync, readdirSync } from 'node:fs';
import { JSDOM } from 'jsdom';

const notes = new URL('../src/pages/notes/', import.meta.url);
const pages = readdirSync(notes, { withFileTypes: true })
  .filter(entry => entry.isDirectory())
  .map(entry => entry.name)
  .filter(slug => {
    try { return readFileSync(new URL(`${slug}/index.md`, notes), 'utf8').includes('ownedResearch: true'); }
    catch { return false; }
  });
const sitemap = readFileSync(new URL('../dist/sitemap-0.xml', import.meta.url), 'utf8');

test('owned research pages have crawlable content, canonical metadata and attribution', () => {
  assert.ok(pages.length > 0);
  const index = new JSDOM(readFileSync(new URL('../dist/notes/index.html', import.meta.url))).window.document;
  for (const slug of pages) {
    const path = `/notes/${slug}/`;
    const url = `https://getmanov.com${path}`;
    const doc = new JSDOM(readFileSync(new URL(`../dist${path}index.html`, import.meta.url))).window.document;
    assert.equal(doc.documentElement.lang, 'en', slug);
    assert.equal(doc.querySelector('link[rel="canonical"]')?.href, url, slug);
    assert.ok(doc.querySelector('meta[name="description"]')?.content, slug);
    assert.ok(sitemap.includes(`<loc>${url}</loc>`), slug);
    assert.ok([...index.querySelectorAll('a')].some(a => a.getAttribute('href') === path), slug);
    const content = doc.querySelector('article');
    assert.ok(content?.textContent.includes('a founder of'), slug);
    const sources = [...content.querySelectorAll('a[href^="https://workworry.com/research/"]')].map(a => a.href);
    assert.ok(sources.length, slug);
    const graph = JSON.parse(doc.querySelector('script[type="application/ld+json"]').textContent)['@graph'];
    const article = graph.find(node => node['@type'] === 'Article');
    assert.equal(article.author['@id'], 'https://getmanov.com/#ivan-getmanov', slug);
    assert.deepEqual(new Set(article.citation.map(item => item.url)), new Set(sources), slug);
    assert.ok(graph.some(node => node['@type'] === 'Organization' && node.founder?.['@id'] === article.author['@id']), slug);
  }
});
