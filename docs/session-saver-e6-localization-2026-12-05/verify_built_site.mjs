import fs from "node:fs";
import path from "node:path";
import { JSDOM } from "jsdom";

const root = path.resolve(process.argv[2] || "/tmp/session-saver-e6-build");
const inventoryPath = path.resolve("docs/session-saver-e6-localization-2026-12-05/english-to-localized-url-inventory.csv");
if (!fs.existsSync(root)) throw new Error(`Build directory not found: ${root}`);
if (!fs.existsSync(inventoryPath)) throw new Error(`URL inventory not found: ${inventoryPath}`);

const inventory = fs.readFileSync(inventoryPath, "utf8").trim().split(/\r?\n/).slice(1).map((line) => {
  const [locale, englishUrl, localizedUrl] = line.split(",");
  return { locale, englishUrl, localizedUrl };
});
const files = [];
function walk(dir) {
  for (const entry of fs.readdirSync(dir, { withFileTypes: true })) {
    const file = path.join(dir, entry.name);
    if (entry.isDirectory()) walk(file); else files.push(file);
  }
}
walk(root);
const htmlFiles = files.filter((file) => file.endsWith(".html"));
const routeToFile = new Map();
for (const file of htmlFiles) {
  const rel = path.relative(root, file).split(path.sep).join("/");
  const route = rel === "index.html" ? "/" : `/${rel.replace(/index\.html$/, "").replace(/\.html$/, "")}`;
  routeToFile.set(route, file);
}
const xmlText = files.filter((file) => file.endsWith(".xml")).map((file) => fs.readFileSync(file, "utf8")).join("\n");
const errors = [];
const localeOpenGraph = { de: "de_DE", fr: "fr_FR", it: "it_IT" };
const localeUi = {
  de: { nav: "Hauptnavigation", tools: "Werkzeuge", category: "ChatGPT-Exportreferenz" },
  fr: { nav: "Navigation principale", tools: "Outils", category: "Référence sur l’exportation ChatGPT" },
  it: { nav: "Navigazione principale", tools: "Strumenti", category: "Riferimento per l’esportazione di ChatGPT" },
};

function collectLanguages(node, values = []) {
  if (Array.isArray(node)) for (const item of node) collectLanguages(item, values);
  else if (node && typeof node === "object") {
    if (node.inLanguage) values.push(node.inLanguage);
    for (const value of Object.values(node)) collectLanguages(value, values);
  }
  return values;
}

for (const item of inventory) {
  const { locale, englishUrl, localizedUrl } = item;
  const file = routeToFile.get(localizedUrl);
  if (!file) {
    errors.push(`${localizedUrl}: missing generated HTML`);
    continue;
  }
  const document = new JSDOM(fs.readFileSync(file, "utf8")).window.document;
  const html = document.documentElement;
  const canonical = document.querySelector('link[rel="canonical"]')?.getAttribute("href");
  if (html.getAttribute("lang") !== locale) errors.push(`${localizedUrl}: html lang is ${html.getAttribute("lang")}`);
  if (canonical !== `https://getmanov.com${localizedUrl}`) errors.push(`${localizedUrl}: self canonical mismatch (${canonical})`);
  if (!document.title.trim()) errors.push(`${localizedUrl}: empty document title`);
  if (!document.querySelector('meta[name="description"]')?.getAttribute("content")?.trim()) errors.push(`${localizedUrl}: missing meta description`);
  if (document.querySelector('meta[property="og:locale"]')?.getAttribute("content") !== localeOpenGraph[locale]) errors.push(`${localizedUrl}: Open Graph locale mismatch`);
  const mainNav = document.querySelector("nav.session-saver-nav");
  if (mainNav?.getAttribute("aria-label") !== localeUi[locale].nav) errors.push(`${localizedUrl}: localized navigation label mismatch`);
  if (mainNav?.querySelector('a[href="/tools/"]')?.textContent.trim() !== localeUi[locale].tools) errors.push(`${localizedUrl}: localized Tools navigation item mismatch`);
  if (localizedUrl.includes("/tools/chatgpt-export-reference/")) {
    const breadcrumbs = [...document.querySelectorAll("nav.reference-breadcrumbs a")].map((node) => node.textContent.trim());
    if (breadcrumbs[0] !== localeUi[locale].tools || breadcrumbs[1] !== localeUi[locale].category) errors.push(`${localizedUrl}: localized category breadcrumbs mismatch`);
  }
  const alternates = new Map([...document.querySelectorAll('link[rel="alternate"][hreflang]')].map((node) => [node.getAttribute("hreflang"), node.getAttribute("href")]));
  const counterparts = [["en", englishUrl], ["de", `/de${englishUrl}`], ["fr", `/fr${englishUrl}`], ["it", `/it${englishUrl}`]];
  for (const [tag, route] of counterparts) {
    if (alternates.get(tag) !== `https://getmanov.com${route}`) errors.push(`${localizedUrl}: hreflang ${tag} missing or incorrect`);
  }
  if (alternates.get("x-default") !== `https://getmanov.com${englishUrl}`) errors.push(`${localizedUrl}: x-default mismatch`);
  const schemas = [...document.querySelectorAll('script[type="application/ld+json"]')].map((node) => {
    try { return JSON.parse(node.textContent); } catch { return null; }
  }).filter(Boolean);
  const languages = schemas.flatMap((schema) => collectLanguages(schema));
  if (!languages.includes(locale)) errors.push(`${localizedUrl}: no localized inLanguage in JSON-LD`);
  if (fs.readFileSync(file, "utf8").includes("ZXQTEXT") || fs.readFileSync(file, "utf8").includes("ZXQFRAG")) errors.push(`${localizedUrl}: unrendered translation placeholder`);
  if (!xmlText.includes(`https://getmanov.com${localizedUrl}`)) errors.push(`${localizedUrl}: missing from sitemap XML`);
}

if (inventory.length !== 132) errors.push(`URL inventory has ${inventory.length} entries, expected 132`);
const report = {
  buildDirectory: root,
  generatedHtmlPages: htmlFiles.length,
  localizedResourcesChecked: inventory.length,
  sitemapXmlFiles: files.filter((file) => file.endsWith(".xml")).map((file) => path.relative(root, file)),
  result: errors.length ? "FAIL" : "PASS",
  errors,
};
console.log(JSON.stringify(report, null, 2));
if (errors.length) process.exit(1);
