import assert from "node:assert/strict";
import { readdir, readFile } from "node:fs/promises";
import { JSDOM } from "jsdom";
import { petSittingSchemaIds } from "../src/lib/pet-sitting-seo.mjs";
import { formatRsd, petSittingBusiness } from "../src/lib/pet-sitting-business.mjs";

const projectRoot = new URL("../", import.meta.url);
const homeVisitGeoJson = JSON.parse(await readFile(new URL("public/data/home-visits-service-areas.geojson", projectRoot), "utf8"));
assert.equal(homeVisitGeoJson.type, "FeatureCollection");
assert.deepEqual(homeVisitGeoJson.features.map((feature) => feature.properties.zone).sort(), ["base", "extended"]);
assert(homeVisitGeoJson.features.every((feature) => feature.geometry.type === "Polygon"));
assert(!JSON.stringify(homeVisitGeoJson.features).toLowerCase().includes("home"), "Service-area GeoJSON must not contain a home marker or label");
const locales = ["ru", "en", "sr"];
const serviceLocales = ["ru", "en", "sr", "hu", "uk", "de"];
const serviceKinds = ["main", "dogs", "cats", "homeVisits"];
const servicePath = (locale, kind) => `/${locale}/novi-sad/pet-sitting/${kind === "main" ? "" : kind === "homeVisits" ? "home-visits/" : `${kind}/`}`;
const articlePath = (locale, slug) => `/${locale}/novi-sad/pet-sitting/${slug}/`;
const absolute = (path) => new URL(path, "https://getmanov.com").href;

function frontmatterValue(source, key) {
  const frontmatter = source.match(/^---\n([\s\S]*?)\n---/)?.[1] ?? "";
  const rawValue = frontmatter.match(new RegExp(`^${key}:\\s*(.+)$`, "m"))?.[1]?.trim();
  if (!rawValue) return undefined;
  const quote = rawValue[0];
  return (quote === '"' || quote === "'") && rawValue.at(-1) === quote
    ? rawValue.slice(1, -1)
    : rawValue;
}

async function discoverSupportArticles(locale) {
  const directory = new URL(`src/pages/${locale}/novi-sad/pet-sitting/`, projectRoot);
  const entries = await readdir(directory, { withFileTypes: true });
  const articles = [];
  for (const entry of entries) {
    if (!entry.isDirectory()) continue;
    const sourceUrl = new URL(`${entry.name}/index.mdx`, directory);
    let source;
    try {
      source = await readFile(sourceUrl, "utf8");
    } catch {
      continue;
    }
    articles.push({
      locale,
      slug: entry.name,
      path: articlePath(locale, entry.name),
      source,
      headline: frontmatterValue(source, "headline"),
      description: frontmatterValue(source, "description"),
      heroImage: frontmatterValue(source, "heroImage"),
      heroImageWidth: Number(frontmatterValue(source, "heroImageWidth")),
      heroImageHeight: Number(frontmatterValue(source, "heroImageHeight")),
      datePublished: frontmatterValue(source, "datePublished"),
      dateModified: frontmatterValue(source, "dateModified"),
      servicePath: frontmatterValue(source, "servicePath"),
      availableLocales: JSON.parse(frontmatterValue(source, "availableLocales") ?? JSON.stringify(serviceLocales)),
    });
  }
  return articles.sort((first, second) => first.slug.localeCompare(second.slug));
}

const discoveredByLocale = Object.fromEntries(await Promise.all(
  locales.map(async (locale) => [locale, await discoverSupportArticles(locale)]),
));
assert.deepEqual(
  discoveredByLocale.ru.map(({ slug }) => slug),
  discoveredByLocale.en.map(({ slug }) => slug),
  "Every discovered support article needs a localized counterpart",
);
assert.deepEqual(
  discoveredByLocale.ru.map(({ slug }) => slug),
  discoveredByLocale.sr.map(({ slug }) => slug),
  "Every discovered RU/EN support article needs a Serbian Latin counterpart",
);
const articles = locales.flatMap((locale) => discoveredByLocale[locale]);
assert(articles.length > 0, "At least one pet-sitting support article must be discovered from the source tree");

async function renderedDocument(path) {
  const html = await readFile(new URL(`dist${path}index.html`, projectRoot), "utf8");
  return { html, document: new JSDOM(html).window.document };
}

function schemaGraph(document, path) {
  const scripts = [...document.querySelectorAll('script[type="application/ld+json"]')];
  assert.equal(scripts.length, 1, `${path} should expose one cohesive JSON-LD block`);
  const schema = JSON.parse(scripts[0].textContent || "{}");
  assert.equal(schema["@context"], "https://schema.org", `${path} needs the Schema.org context`);
  assert(Array.isArray(schema["@graph"]), `${path} needs a connected @graph`);
  const ids = schema["@graph"].map((item) => item["@id"]).filter(Boolean);
  assert.equal(new Set(ids).size, ids.length, `${path} must not duplicate entity @id values`);
  return schema["@graph"];
}

const hasType = (item, type) => Array.isArray(item?.["@type"])
  ? item["@type"].includes(type)
  : item?.["@type"] === type;
const entitiesOfType = (graph, type) => graph.filter((item) => hasType(item, type));
const entityOfType = (graph, type, path) => {
  const matches = entitiesOfType(graph, type);
  assert.equal(matches.length, 1, `${path} should contain exactly one ${type} entity`);
  return matches[0];
};

function validateAbsoluteSchemaUrls(value, path, parentKey = "") {
  if (Array.isArray(value)) {
    value.forEach((item) => validateAbsoluteSchemaUrls(item, path, parentKey));
    return;
  }
  if (!value || typeof value !== "object") return;
  for (const [key, child] of Object.entries(value)) {
    if (["@id", "url", "contentUrl", "item"].includes(key) && typeof child === "string") {
      assert.match(child, /^https:\/\//, `${path} schema ${key} must be an absolute HTTPS URL`);
    }
    validateAbsoluteSchemaUrls(child, path, key || parentKey);
  }
}

function validatePrivacyAndEntityTypes(graph, path) {
  const serialized = JSON.stringify(graph);
  for (const privateProperty of ["streetAddress", "postalCode", "geo", "latitude", "longitude"]) {
    assert(!serialized.includes(`"${privateProperty}"`), `${path} must not expose private residential ${privateProperty}`);
  }
  assert.equal(entitiesOfType(graph, "LocalBusiness").length, 0, `${path} must not force a LocalBusiness entity`);
  assert.equal(entitiesOfType(graph, "Offer").length, 0, `${path} must not flatten tiered pricing into an Offer`);
  assert.equal(entitiesOfType(graph, "AggregateOffer").length, 0, `${path} must not flatten tiered pricing into an AggregateOffer`);
  validateAbsoluteSchemaUrls(graph, path);
}

function validateHead(document, path, locale, expectedCounterpart, expectedImage, width, height, pageType, availableLocales = serviceLocales) {
  const title = document.querySelector("title")?.textContent;
  const description = document.querySelector('meta[name="description"]')?.content;
  const canonicalUrl = absolute(path);
  const languageTag = locale === "sr" ? "sr-Latn" : locale;
  assert.equal(document.documentElement.lang, languageTag, `${path} needs the correct document language`);
  assert.equal(document.querySelectorAll('link[rel="canonical"]').length, 1, `${path} needs one canonical`);
  assert.equal(document.querySelector('link[rel="canonical"]')?.href, canonicalUrl, `${path} needs a self-referencing canonical`);
  assert.equal(document.querySelector('meta[name="robots"]')?.content, "index,follow,max-image-preview:large", `${path} must be indexable with large image previews`);
  const localePath = (targetLocale) => canonicalUrl.replace(/^https:\/\/getmanov\.com\/(?:ru|en|sr|hu|uk|de)(?=\/)/, `https://getmanov.com/${targetLocale}`);
  const localeTags = { ru: "ru", en: "en", sr: "sr-Latn", hu: "hu", uk: "uk", de: "de" };
  const expectedAlternates = Object.fromEntries([
    ...availableLocales.map((targetLocale) => [localeTags[targetLocale], localePath(targetLocale)]),
    ["x-default", localePath(availableLocales.includes("en") ? "en" : locale)],
  ]);
  for (const [hreflang, href] of Object.entries(expectedAlternates)) {
    assert.equal(document.querySelector(`link[rel="alternate"][hreflang="${hreflang}"]`)?.href, href, `${path} has the wrong ${hreflang} alternate`);
  }
  assert.deepEqual(
    [...document.querySelectorAll('link[rel="alternate"][hreflang]')].map((link) => link.hreflang).sort(),
    Object.keys(expectedAlternates).sort(),
    `${path} must only advertise its available localized pages`,
  );
  assert.equal(document.querySelector('meta[property="og:type"]')?.content, pageType, `${path} has the wrong Open Graph type`);
  assert.equal(document.querySelector('meta[property="og:title"]')?.content, title, `${path} Open Graph title must match its unique title`);
  assert.equal(document.querySelector('meta[property="og:description"]')?.content, description, `${path} Open Graph description must match its description`);
  assert.equal(document.querySelector('meta[property="og:url"]')?.content, canonicalUrl, `${path} Open Graph URL must match canonical`);
  assert.equal(document.querySelector('meta[property="og:image"]')?.content, expectedImage, `${path} needs its preferred Open Graph image`);
  assert.equal(document.querySelector('meta[property="og:image:secure_url"]')?.content, expectedImage, `${path} needs its secure preferred image`);
  assert.equal(document.querySelector('meta[property="og:image:width"]')?.content, String(width), `${path} needs the real preferred-image width`);
  assert.equal(document.querySelector('meta[property="og:image:height"]')?.content, String(height), `${path} needs the real preferred-image height`);
  assert.equal(document.querySelector('meta[name="twitter:image"]')?.content, expectedImage, `${path} needs the same preferred social image`);
  assert.equal(document.querySelector('meta[name="twitter:card"]')?.content, "summary_large_image", `${path} needs a large-image social card`);
  assert(document.querySelector('meta[property="og:image:alt"]')?.content, `${path} needs preferred-image alt text`);
  return { title, description, canonicalUrl };
}

function validateCommonGraph(graph, path, head, expectedImage, width, height) {
  validatePrivacyAndEntityTypes(graph, path);
  const website = entityOfType(graph, "WebSite", path);
  const webPage = entityOfType(graph, "WebPage", path);
  const image = entityOfType(graph, "ImageObject", path);
  const breadcrumb = entityOfType(graph, "BreadcrumbList", path);
  assert.equal(website["@id"], petSittingSchemaIds.website, `${path} should reuse the site entity`);
  assert.equal(webPage["@id"], `${head.canonicalUrl}#webpage`);
  assert.equal(webPage.url, head.canonicalUrl);
  assert.equal(webPage.name, head.title);
  assert.equal(webPage.description, head.description);
  assert.deepEqual(webPage.isPartOf, { "@id": petSittingSchemaIds.website });
  assert.deepEqual(webPage.primaryImageOfPage, { "@id": image["@id"] });
  assert.deepEqual(webPage.breadcrumb, { "@id": breadcrumb["@id"] });
  assert.equal(image.url, expectedImage);
  assert.equal(image.contentUrl, expectedImage);
  assert.equal(image.width, width);
  assert.equal(image.height, height);
  assert.equal(image.representativeOfPage, true);
  assert.equal(breadcrumb.itemListElement.at(-1)?.item, head.canonicalUrl, `${path} breadcrumb must end at canonical`);
  assert.deepEqual(breadcrumb.itemListElement.map((item) => item.position), breadcrumb.itemListElement.map((_, index) => index + 1));
  return { webPage, image, breadcrumb };
}

function validateVisibleFaq(graph, document, path) {
  const faq = entityOfType(graph, "FAQPage", path);
  const normalizeFaqText = (text) => text?.replace(/[‘’]/g, "'").replace(/\s+/g, " ").trim();
  const visibleDetails = [...document.querySelectorAll(".faq-list details, details.pet-article-billing-faq")];
  const visibleFaq = new Map(visibleDetails.map((details) => [
    normalizeFaqText(details.querySelector("summary")?.textContent),
    normalizeFaqText(details.querySelector("p")?.textContent),
  ]));
  for (const heading of document.querySelectorAll(".pet-article h3, .pet-article h4")) {
    if (heading.nextElementSibling?.tagName !== "P") continue;
    visibleFaq.set(
      normalizeFaqText(heading.textContent),
      normalizeFaqText(heading.nextElementSibling.textContent),
    );
  }
  for (const question of faq.mainEntity) {
    const name = normalizeFaqText(question.name);
    const answer = normalizeFaqText(question.acceptedAnswer.text);
    assert.equal(visibleFaq.get(name), answer, `${path} FAQ schema must exactly match the visible answer for: ${name}`);
  }
  if (document.querySelector(".faq-list")) {
    assert.equal(faq.mainEntity.length, visibleDetails.length, `${path} FAQ schema must cover every visible money-page FAQ`);
  }
}

const renderedMoneyPages = new Map();
const auditedGraphs = [];
const serviceSignatures = new Map();
const allTitles = [];
const allDescriptions = [];
const allCanonicalUrls = [];
for (const locale of serviceLocales) {
  for (const kind of serviceKinds) {
    const path = servicePath(locale, kind);
    const { document } = await renderedDocument(path);
    renderedMoneyPages.set(`${locale}:${kind}`, document);
    const counterpart = servicePath(locale === "ru" ? "en" : "ru", kind);
    const hero = document.querySelector(".pet-hero img, .hv-hero img");
    const expectedImage = absolute(hero?.getAttribute("src"));
    const width = Number(hero?.getAttribute("width"));
    const height = Number(hero?.getAttribute("height"));
    const head = validateHead(document, path, locale, counterpart, expectedImage, width, height, "website");
    const graph = schemaGraph(document, path);
    auditedGraphs.push(graph);
    const { webPage, image } = validateCommonGraph(graph, path, head, expectedImage, width, height);
    assert.equal(webPage.inLanguage, locale === "sr" ? "sr-Latn" : locale, `${path} WebPage language must match the document`);
    const service = entityOfType(graph, "Service", path);
    assert.equal(service["@id"], petSittingSchemaIds.services[kind], `${path} needs its stable service entity`);
    assert.equal(service.description, head.description);
    assert.deepEqual(service.image, { "@id": image["@id"] });
    assert.deepEqual(service.subjectOf, { "@id": webPage["@id"] });
    assert.deepEqual(webPage.mainEntity, { "@id": service["@id"] });
    assert.deepEqual(service.provider, [
      { "@id": petSittingSchemaIds.anna },
      { "@id": petSittingSchemaIds.ivan },
    ]);
    assert.deepEqual(
      new Set(service.areaServed.map((area) => area.name)),
      new Set(["Novi Sad", "Petrovaradin"]),
    );
    assert.deepEqual(new Set(entitiesOfType(graph, "Person").map((person) => person["@id"])), new Set([petSittingSchemaIds.ivan, petSittingSchemaIds.anna]));
    const ivan = graph.find((entity) => entity["@id"] === petSittingSchemaIds.ivan);
    const anna = graph.find((entity) => entity["@id"] === petSittingSchemaIds.anna);
    assert(ivan && hasType(ivan, "Person"), `${path} needs the shared Ivan Person entity`);
    assert.equal(ivan.name, "Ivan Getmanov");
    assert.deepEqual(ivan.alternateName, ["Иван", "Ваня"]);
    assert(anna && hasType(anna, "Person"), `${path} needs the shared Anna Person entity`);
    assert.equal(anna.name, "Anna Iakushko");
    assert.equal(anna.alternateName, "Аня");
    const oldAnnaFragment = ["#anna", "pet-sitter"].join("-");
    assert(!JSON.stringify(graph).includes(oldAnnaFragment), `${path} must not reference Anna's retired entity ID`);
    const signature = {
      "@type": service["@type"],
      "@id": service["@id"],
      provider: service.provider,
      areaServed: service.areaServed,
      image: service.image,
    };
    if (serviceSignatures.has(kind)) {
      assert.deepEqual(signature, serviceSignatures.get(kind), `${path} must describe the shared ${kind} Service consistently across locales`);
    } else {
      serviceSignatures.set(kind, signature);
    }
    const bodyText = document.body.textContent;
    const pairWording = {
      ru: "Аня и Ваня",
      en: "Anna and Ivan",
      sr: "Ana i Ivan",
      hu: "Anna és Ivan",
      uk: "Анна та Іван",
      de: "Anna und Ivan",
    }[locale];
    assert(bodyText.includes(pairWording), `${path} should use the localized pair wording`);
    if (locale === "ru") assert.doesNotMatch(bodyText, /Аня и Иван/, `${path} should use the conversational RU pair wording`);
    if (locale === "en") assert.doesNotMatch(bodyText, /Anna and Vanya/);
    if (kind === "main") {
      const expectedHeroAlt = {
        ru: "Аня с нашим котом",
        en: "Anna holding one of our cats",
        sr: "Ana drži jednu od naših mačaka",
        hu: "Anna az egyik macskájával",
        uk: "Анна тримає на руках одного зі своїх котів",
        de: "Anna hält eine ihrer Katzen im Arm",
      }[locale];
      assert.equal(hero.getAttribute("alt"), expectedHeroAlt, `${path} needs image-grounded hero alt text`);
      assert.equal(document.querySelector('meta[property="og:image:alt"]')?.content, expectedHeroAlt);
      assert.equal(document.querySelector('meta[name="twitter:image:alt"]')?.content, expectedHeroAlt);
      const [capacityQuestion, expectedCapacityAnswer] = {
        ru: ["Сколько животных у вас бывает одновременно?", "Одновременно берём максимум двух гостевых животных — и только от одних хозяев. То есть к вашему питомцу не подселим незнакомое животное другого клиента."],
        en: ["How many guest pets do you host at once?", "We host no more than two guest pets at once, and only from the same owners. We won’t place an unfamiliar animal from another client with your pet."],
        sr: ["Koliko ljubimaca čuvate istovremeno?", "Primamo najviše dva ljubimca iz istog domaćinstva. Nećemo smestiti nepoznatu životinju drugog klijenta uz vašeg ljubimca."],
        hu: ["Hány vendégállatot fogadnak egyszerre?", "Egyszerre legfeljebb két vendégállatot fogadunk, és csak ugyanabból a háztartásból. Kedvencéhez tehát nem kerül egy másik ügyfél ismeretlen állata."],
        uk: ["Скільки тварин ви приймаєте одночасно?", "Одночасно приймаємо не більш як двох тварин і лише з одного домогосподарства. До вашого улюбленця не підселятимемо тварину іншого клієнта."],
        de: ["Wie viele Gasttiere nehmen Sie gleichzeitig auf?", "Gleichzeitig betreuen wir höchstens zwei Gasttiere und nur aus demselben Haushalt. Ihr Tier wird also nicht mit einem fremden Tier eines anderen Kunden zusammengebracht."],
      }[locale];
      const capacityDetails = [...document.querySelectorAll(".faq-list details")]
        .find((details) => details.querySelector("summary")?.textContent.trim() === capacityQuestion);
      assert.equal(capacityDetails?.querySelector("p")?.textContent.trim(), expectedCapacityAnswer);
      const faq = entityOfType(graph, "FAQPage", path);
      assert.equal(
        faq.mainEntity.find((item) => item.name === capacityQuestion)?.acceptedAnswer?.text,
        expectedCapacityAnswer,
        `${path} capacity policy must match in visible copy and FAQ schema`,
      );
    }
    if (kind === "homeVisits") {
      assert.equal(service["@id"], petSittingSchemaIds.services.homeVisits);
      assert.notEqual(service["@id"], petSittingSchemaIds.services.main);
      assert(document.querySelector('form[data-home-form]'), `${path} needs the home-visit enquiry form`);
      assert(!document.querySelector('[name="quantity"]'), `${path} short form must not ask for pet quantity`);
      assert.deepEqual([...document.querySelectorAll('[name="visitsPerDay"]')].map((input) => Number(input.value)), [1, 2, 3]);
      assert.equal(document.querySelectorAll('[name="dogWalk"]').length, 2, `${path} needs one-tap dog-walk options`);
      assert(!document.querySelector('[name="specialCare"]'), `${path} short form must not ask for medication separately`);
      assert(document.querySelector('[name="optionalComment"]:not([required])'), `${path} needs one optional comment field`);
      assert.deepEqual([...document.querySelectorAll('[name="petType"]')].map((input) => input.value), ["cat", "dog", "cat_and_dog"]);
      assert(!document.querySelector('select[name="petType"], select[name="visitsPerDay"]'), `${path} one-tap controls must not be dropdowns`);
      assert(document.querySelector('[data-home-visit-dates]'), `${path} needs the date-range calendar`);
      assert(document.querySelector('[name="telegramUsername"][required]'), `${path} needs Telegram as the only required text field`);
      assert(document.querySelector('[name="serviceZone"]'), `${path} needs map-derived service zone input`);
      assert(document.querySelector('[name="approximateLatitude"]') && document.querySelector('[name="approximateLongitude"]'), `${path} needs coarse map location inputs`);
      assert(document.body.textContent.includes(`${formatRsd(petSittingBusiness.homeVisits.standardVisitPrice, locale)} RSD`), `${path} needs the configured standard-visit price`);
      assert(document.body.textContent.includes(`${formatRsd(petSittingBusiness.homeVisits.dogVisitWithWalkPrice, locale)} RSD`), `${path} needs the configured dog-with-walk price`);
      assert(!/Standalone ~30|Отдельная прогулка/.test(document.body.textContent), `${path} must not sell a standalone walk`);
      assert(!document.body.textContent.includes("Zone 1") && !document.body.textContent.includes("Zone 2"), `${path} must not expose retired zone pricing`);
      assert(document.body.textContent.includes(petSittingBusiness.homeVisits.reportingCopy[locale]), `${path} needs the configured after-every-visit reporting promise`);
      if (["ru", "en", "sr"].includes(locale)) {
        const heroFacts = document.querySelector(".hv-hero .hero-facts")?.textContent ?? "";
        const expectedHeroFacts = locale === "en"
          ? ["1,500 RSD", "green area", "+500 RSD", "30–60 minutes", "1–3 visits", "photos", "videos", "every visit"]
          : locale === "sr"
            ? ["1.500 RSD", "zelenoj zoni", "+500 RSD", "30–60 minuta", "1–3 posete", "fotografije", "video-snimci", "posle svake posete"]
            : ["1 500 RSD", "зелёной зоне", "+500 RSD", "30–60 минут", "1–3 визита", "фото", "видео", "после каждого визита"];
        for (const fact of expectedHeroFacts) {
          assert(heroFacts.toLowerCase().includes(fact.toLowerCase()), `${path} hero facts should include ${fact}`);
        }
      }
      assert.equal(document.querySelectorAll('.home-visits-page .eyebrow').length, 1, `${path} should keep only the useful hero context label`);
      assert(document.querySelector('.proof-section .media-gallery'), `${path} needs the expandable full gallery`);
      assert(document.querySelector('[data-service-area-map][data-geojson="/data/home-visits-service-areas.geojson"]'), `${path} needs the interactive GeoJSON service-area map`);
      assert(document.querySelector('[data-map-canvas][role="application"]'), `${path} needs an accessible interactive map label`);
      assert(document.querySelector(".service-map-legend"), `${path} needs a visible map legend`);
      assert(!document.querySelector('img[src="/images/pet-sitting/home-visits-area.svg"]'), `${path} must not retain the static map`);
      const localizedCity = { ru: "Нови-Сад", en: "Novi Sad", sr: "Novi Sad", hu: "Újvidék", uk: "Новому Саді", de: "Novi Sad" }[locale];
      assert(document.body.textContent.includes(localizedCity), `${path} should name its service city in the page language`);
      assert(document.querySelector(`a[href="${servicePath(locale, "main")}"]`), `${path} must link back to boarding`);
      assert(!document.querySelector('[data-pet-calendar]'), `${path} must not reuse the boarding calendar`);
      assert.deepEqual(
        [...document.querySelectorAll("[data-page-section]")].map((section) => section.dataset.pageSection),
        ["hero", "proof", "area-price", "request", "how", "includes", "people", "fit", "boarding", "guides", "faq", "final-cta"],
        `${path} needs the requested conversion hierarchy`,
      );
    }
    validateVisibleFaq(graph, document, path);
    allTitles.push(head.title);
    allDescriptions.push(head.description);
    allCanonicalUrls.push(head.canonicalUrl);
  }
}

for (const article of articles) {
  const { document } = await renderedDocument(article.path);
  const counterpart = articlePath(article.locale === "ru" ? "en" : "ru", article.slug);
  const expectedImage = absolute(article.heroImage);
  const head = validateHead(
    document,
    article.path,
    article.locale,
    counterpart,
    expectedImage,
    article.heroImageWidth,
    article.heroImageHeight,
    "article",
    article.availableLocales,
  );
  const graph = schemaGraph(document, article.path);
  auditedGraphs.push(graph);
  const { webPage, image } = validateCommonGraph(
    graph,
    article.path,
    head,
    expectedImage,
    article.heroImageWidth,
    article.heroImageHeight,
  );
  const articleEntity = entityOfType(graph, "Article", article.path);
  const articleLanguage = article.locale === "sr" ? "sr-Latn" : article.locale;
  assert.equal(webPage.inLanguage, articleLanguage, `${article.path} WebPage language must match the document`);
  assert.equal(entitiesOfType(graph, "Service").length, 0, `${article.path} must not be marked as a Service page`);
  assert.equal(articleEntity.headline, document.querySelector(".pet-article h1")?.textContent.trim(), `${article.path} Article headline must match the visible H1`);
  assert.equal(articleEntity.headline, article.headline);
  assert.equal(articleEntity.description, article.description);
  assert.equal(articleEntity.inLanguage, articleLanguage);
  assert.equal(articleEntity.datePublished, article.datePublished);
  assert.equal(articleEntity.dateModified, article.dateModified);
  assert.equal(document.querySelector('meta[property="article:published_time"]')?.content, article.datePublished);
  assert.equal(document.querySelector('meta[property="article:modified_time"]')?.content, article.dateModified);
  assert.deepEqual(articleEntity.mainEntityOfPage, { "@id": webPage["@id"] });
  assert.deepEqual(webPage.mainEntity, { "@id": articleEntity["@id"] });
  assert.deepEqual(articleEntity.image, { "@id": image["@id"] });
  assert.deepEqual(articleEntity.author, { "@id": petSittingSchemaIds.ivan });
  assert.deepEqual(articleEntity.publisher, { "@id": petSittingSchemaIds.ivan });
  assert.deepEqual(new Set(entitiesOfType(graph, "Person").map((person) => person["@id"])), new Set([petSittingSchemaIds.ivan]));
  const ivan = graph.find((entity) => entity["@id"] === petSittingSchemaIds.ivan);
  assert.equal(ivan?.name, "Ivan Getmanov");
  assert.deepEqual(ivan?.alternateName, ["Иван", "Ваня"]);
  const bodyText = document.body.textContent;
  if (article.locale === "ru") assert.doesNotMatch(bodyText, /Аня и Иван/);
  else assert.doesNotMatch(bodyText, /Anna and Vanya/);
  const kind = article.servicePath.endsWith("/dogs/") ? "dogs" : article.servicePath.endsWith("/cats/") ? "cats" : "main";
  assert.deepEqual(articleEntity.about, { "@id": petSittingSchemaIds.services[kind] });
  assert(document.querySelector(`a[href="${article.servicePath}"]`), `${article.path} must link to its relevant money page`);
  assert(document.querySelector(`.pet-article img[src="${article.heroImage}"]`), `${article.path} preferred image must be visible in the article`);
  assert.equal(entitiesOfType(graph, "VideoObject").length, 0, `${article.path} must not invent incomplete VideoObject metadata`);
  if (["pet-care-handoff-checklist", "pet-care-options"].includes(article.slug)) {
    assert.equal(entitiesOfType(graph, "FAQPage").length, 0, `${article.path} must not add FAQ markup without a visible FAQ`);
  } else {
    validateVisibleFaq(graph, document, article.path);
  }
  allTitles.push(head.title);
  allDescriptions.push(head.description);
  allCanonicalUrls.push(head.canonicalUrl);
}

for (const locale of locales) {
  for (const article of discoveredByLocale[locale]) {
    const linkedFromMoneyPage = serviceKinds.some((kind) =>
      renderedMoneyPages.get(`${locale}:${kind}`)?.querySelector(`a[href="${article.path}"]`),
    );
    assert(linkedFromMoneyPage, `${article.path} must be linked from at least one localized money page`);
  }
}

const handoffComponent = await readFile(new URL("src/components/PetCareHandoffChecklist.astro", projectRoot), "utf8");
assert.match(handoffComponent, /window\.print\(\)/, "The handoff worksheet must expose the browser's native print action");
assert.doesNotMatch(handoffComponent, /\b(fetch|localStorage|sessionStorage|gtag|dataLayer)\b/, "Worksheet answers must not be sent to storage or analytics");
for (const locale of locales) {
  const routeFor = (slug) => articlePath(locale, slug);
  const handoffPath = routeFor("pet-care-handoff-checklist");
  const { document: handoff } = await renderedDocument(handoffPath);
  const worksheet = handoff.querySelector(".pet-care-handoff");
  assert(worksheet, `${handoffPath} must render the handoff worksheet`);
  assert.equal(worksheet.querySelectorAll("form").length, 0, `${handoffPath} must not submit worksheet data`);
  assert.equal(worksheet.querySelectorAll("textarea").length, 15, `${handoffPath} must cover the seven handoff topics`);
  assert.equal(worksheet.querySelectorAll("label[for]").length, 15, `${handoffPath} must label every worksheet field`);
  assert.equal(worksheet.querySelectorAll("button[data-print-handoff]").length, 1, `${handoffPath} needs one print action`);
  for (const slug of ["how-to-choose-a-pet-sitter", "pet-care-options", "home-visits", "cats", "dogs"]) {
    assert(worksheet.querySelector(`a[href="${routeFor(slug)}"]`), `${handoffPath} must link to ${slug}`);
  }
  const handoffGraph = schemaGraph(handoff, handoffPath);
  assert.equal(entitiesOfType(handoffGraph, "FAQPage").length, 0, `${handoffPath} must not add unsupported FAQ markup`);

  const directoryPath = routeFor("pet-care-options");
  const { document: directory } = await renderedDocument(directoryPath);
  assert(directory.querySelector(".pet-care-reference .disclosure")?.textContent.includes("GetManov"), `${directoryPath} must disclose GetManov's inclusion`);
  assert.equal(directory.querySelectorAll(".provider-card").length, 7, `${directoryPath} must compare the researched local providers`);
  assert.equal(directory.querySelectorAll(".platform-list li").length, 7, `${directoryPath} must list the reviewed discovery platforms`);
  for (const slug of ["", "prices", "home-visits", "pet-sitter-vs-boarding", "how-to-choose-a-pet-sitter", "pet-care-handoff-checklist"]) {
    const path = slug ? routeFor(slug) : servicePath(locale, "main");
    assert(directory.querySelector(`a[href="${path}"]`), `${directoryPath} must link to ${slug || "home boarding"}`);
  }

  const selectionPath = routeFor("how-to-choose-a-pet-sitter");
  const { document: selection } = await renderedDocument(selectionPath);
  for (const slug of ["pet-care-options", "pet-care-handoff-checklist", "home-visits", "prices"]) {
    assert(selection.querySelector(`.pet-article a[href="${routeFor(slug)}"]`), `${selectionPath} must link to ${slug}`);
  }
  const { document: comparison } = await renderedDocument(articlePath(locale, "pet-sitter-vs-boarding"));
  assert(comparison.querySelector(`.pet-article a[href="${selectionPath}"]`), `${articlePath(locale, "pet-sitter-vs-boarding")} must link to sitter-selection guidance`);
  for (const slug of ["prepare-dog-for-boarding", "prepare-cat-for-boarding"]) {
    const { document: preparation } = await renderedDocument(articlePath(locale, slug));
    assert(preparation.querySelector(`.pet-article a[href="${handoffPath}"]`), `${articlePath(locale, slug)} must link to the handoff worksheet`);
  }
}

assert.equal(new Set(allTitles).size, allTitles.length, "Every audited pet-sitting page needs a unique title and og:title");
assert.equal(new Set(allDescriptions).size, allDescriptions.length, "Every audited pet-sitting page needs a unique description and og:description");
assert.equal(new Set(allCanonicalUrls).size, allCanonicalUrls.length, "Every audited pet-sitting page needs a unique canonical and og:url");

const definedEntityIds = new Set(auditedGraphs.flatMap((graph) => graph.map((entity) => entity["@id"]).filter(Boolean)));
function validateEntityReferences(value) {
  if (Array.isArray(value)) return value.forEach(validateEntityReferences);
  if (!value || typeof value !== "object") return;
  if (typeof value["@id"] === "string") {
    assert(definedEntityIds.has(value["@id"]), `Unresolved pet-sitting entity reference: ${value["@id"]}`);
  }
  Object.values(value).forEach(validateEntityReferences);
}
auditedGraphs.forEach(validateEntityReferences);

async function filesBelow(directory) {
  const entries = await readdir(directory, { withFileTypes: true });
  const files = [];
  for (const entry of entries) {
    const item = new URL(entry.isDirectory() ? `${entry.name}/` : entry.name, directory);
    if (entry.isDirectory()) files.push(...await filesBelow(item));
    else files.push(item);
  }
  return files;
}

const privatePhoneDigits = ["381", "628", "426", "881"].join("");
const approvedMessagingUrls = [
  "https://wa.me/381628426881",
  "viber://chat?number=%2B381628426881",
];
for (const file of await filesBelow(new URL("dist/", projectRoot))) {
  let contents = await readFile(file, "utf8");
  for (const url of approvedMessagingUrls) contents = contents.replaceAll(url, "");
  assert.equal(contents.includes(privatePhoneDigits), false, `Private phone number leaked outside approved messaging links in ${file.pathname}`);
}

const sitemapNames = (await readdir(new URL("dist/", projectRoot))).filter((name) => /^sitemap.*\.xml$/.test(name));
const sitemap = (await Promise.all(sitemapNames.map((name) => readFile(new URL(`dist/${name}`, projectRoot), "utf8")))).join("\n");
for (const locale of locales) {
  for (const slug of ["how-to-choose-a-pet-sitter", "pet-care-options", "pet-care-handoff-checklist"]) {
    assert(sitemap.includes(absolute(articlePath(locale, slug))), `${articlePath(locale, slug)} must be included in the sitemap`);
  }
}

console.log(`Pet-sitting SEO checks passed for 8 money pages and ${articles.length} discovered localized support articles.`);
