import { readFile } from 'node:fs/promises';

const directory = new URL('../docs/workworry-owned-research-2026-12-19/', import.meta.url);
const baseline = new Set(JSON.parse(await readFile(new URL('sitemap-baseline.json', directory), 'utf8')));
const input = process.argv[2];
const xml = input
  ? await readFile(input, 'utf8')
  : await (async () => {
      const response = await fetch('https://workworry.com/sitemap.xml', { signal: AbortSignal.timeout(30000) });
      if (!response.ok) throw new Error(`Sitemap returned HTTP ${response.status}`);
      return response.text();
    })();
if (!/<(?:\w+:)?urlset\b/.test(xml)) throw new Error('Expected a sitemap URL set');
const urls = new Set([...xml.matchAll(/<loc>([^<]+)<\/loc>/g)]
  .map(match => match[1].replaceAll('&amp;', '&'))
  .filter(url => /^https:\/\/workworry\.com\/research\/(?:[^/]+\/)?$/.test(url)));
if (!urls.has('https://workworry.com/research/')) throw new Error('Research index missing from sitemap');
console.log(JSON.stringify({
  checkedAt: new Date().toISOString(),
  newUrls: [...urls].filter(url => !baseline.has(url)).sort(),
  missingUrls: [...baseline].filter(url => !urls.has(url)).sort(),
  note: 'Review new or changed pages for evidence and editorial fit. Sitemap membership alone does not establish indexing.'
}, null, 2));
