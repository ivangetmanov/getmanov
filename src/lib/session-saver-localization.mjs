import { existsSync, readFileSync } from "node:fs";
import { join } from "node:path";

export const SESSION_SAVER_LOCALES = [
  {
    languageTag: "en",
    routeSlug: "",
    shortLabel: "EN",
    nativeName: "English",
    ui: {
      language: "Page language", navLabel: "Main navigation", tools: "Tools", caseStudies: "Case studies", notes: "Notes",
      home: "Home", skip: "Skip to content", toc: "Table of contents", author: "Written by", aboutAuthor: "About Ivan Getmanov",
      ctaEyebrow: "Free browser tool", ctaTitle: "Try ChatGPT Session Saver",
      ctaDescription: "Turn one active ChatGPT conversation into clean local Q&A notes.",
      footerContact: "Contact", footerAbout: "What this is",
      footerAboutText: "A personal lab: experiments, case-based research, tools, and notes.",
      footerStatus: "Status", footerStatusText: "Site is live. I actively publish and update articles.", openTool: "Open tool",
    },
  },
  {
    languageTag: "ru", routeSlug: "ru", shortLabel: "RU", nativeName: "Русский",
    ui: {
      language: "Язык страницы", navLabel: "Главная навигация", tools: "Инструменты", caseStudies: "Кейсы", notes: "Статьи",
      home: "Главная", skip: "К основному содержимому", toc: "Содержание", author: "Автор", aboutAuthor: "Об Иване Гетманове",
      ctaEyebrow: "Бесплатный инструмент для браузера", ctaTitle: "Попробовать ChatGPT Session Saver",
      ctaDescription: "Сохраните активный диалог ChatGPT в удобные локальные заметки «вопрос — ответ».",
      footerContact: "Контакты", footerAbout: "О сайте",
      footerAboutText: "Личная лаборатория экспериментов, исследований на реальных примерах, инструментов и заметок.",
      footerStatus: "Статус", footerStatusText: "Сайт работает. Я регулярно публикую и обновляю материалы.", openTool: "Открыть инструмент",
    },
  },
  {
    languageTag: "pt-BR", routeSlug: "pt-br", shortLabel: "PT-BR", nativeName: "Português (Brasil)",
    ui: {
      language: "Idioma da página", navLabel: "Navegação principal", tools: "Ferramentas", caseStudies: "Estudos de caso", notes: "Artigos",
      home: "Início", skip: "Pular para o conteúdo", toc: "Sumário", author: "Escrito por", aboutAuthor: "Sobre Ivan Getmanov",
      ctaEyebrow: "Ferramenta gratuita para navegador", ctaTitle: "Conheça o ChatGPT Session Saver",
      ctaDescription: "Transforme uma conversa ativa do ChatGPT em anotações locais organizadas em perguntas e respostas.",
      footerContact: "Contato", footerAbout: "Sobre o site",
      footerAboutText: "Um laboratório pessoal de experimentos, pesquisas de casos, ferramentas e artigos.",
      footerStatus: "Status", footerStatusText: "O site está no ar e recebe publicações e atualizações.", openTool: "Abrir ferramenta",
    },
  },
  {
    languageTag: "es", routeSlug: "es", shortLabel: "ES", nativeName: "Español",
    ui: {
      language: "Idioma de la página", navLabel: "Navegación principal", tools: "Herramientas", caseStudies: "Casos de estudio", notes: "Artículos",
      home: "Inicio", skip: "Saltar al contenido", toc: "Índice", author: "Escrito por", aboutAuthor: "Acerca de Ivan Getmanov",
      ctaEyebrow: "Herramienta gratuita para el navegador", ctaTitle: "Prueba ChatGPT Session Saver",
      ctaDescription: "Convierte una conversación activa de ChatGPT en notas locales ordenadas por preguntas y respuestas.",
      footerContact: "Contacto", footerAbout: "Acerca del sitio",
      footerAboutText: "Un laboratorio personal de experimentos, investigación basada en casos, herramientas y artículos.",
      footerStatus: "Estado", footerStatusText: "El sitio está activo y publico y actualizo artículos con regularidad.", openTool: "Abrir herramienta",
    },
  },
  {
    languageTag: "de", routeSlug: "de", shortLabel: "DE", nativeName: "Deutsch",
    ui: {
      language: "Seitensprache", navLabel: "Hauptnavigation", tools: "Werkzeuge", caseStudies: "Fallstudien", notes: "Artikel",
      home: "Startseite", skip: "Zum Inhalt springen", toc: "Inhaltsverzeichnis", author: "Verfasst von", aboutAuthor: "Über Ivan Getmanov",
      ctaEyebrow: "Kostenloses Browser-Tool", ctaTitle: "ChatGPT Session Saver ausprobieren",
      ctaDescription: "Eine aktive ChatGPT-Unterhaltung in übersichtliche lokale Fragen-und-Antworten-Notizen umwandeln.",
      footerContact: "Kontakt", footerAbout: "Über diese Website",
      footerAboutText: "Ein persönliches Labor für Experimente, fallbasierte Forschung, Tools und Artikel.",
      footerStatus: "Status", footerStatusText: "Die Website ist online. Artikel werden regelmäßig veröffentlicht und aktualisiert.", openTool: "Tool öffnen",
    },
  },
  {
    languageTag: "fr", routeSlug: "fr", shortLabel: "FR", nativeName: "Français",
    ui: {
      language: "Langue de la page", navLabel: "Navigation principale", tools: "Outils", caseStudies: "Études de cas", notes: "Articles",
      home: "Accueil", skip: "Aller au contenu", toc: "Sommaire", author: "Rédigé par", aboutAuthor: "À propos d’Ivan Getmanov",
      ctaEyebrow: "Outil gratuit pour navigateur", ctaTitle: "Découvrir ChatGPT Session Saver",
      ctaDescription: "Transformer une conversation ChatGPT active en notes locales structurées en questions et réponses.",
      footerContact: "Contact", footerAbout: "À propos du site",
      footerAboutText: "Un laboratoire personnel d’expériences, d’études de cas, d’outils et d’articles.",
      footerStatus: "Statut", footerStatusText: "Le site est en ligne et ses articles sont régulièrement publiés et mis à jour.", openTool: "Ouvrir l’outil",
    },
  },
  {
    languageTag: "it", routeSlug: "it", shortLabel: "IT", nativeName: "Italiano",
    ui: {
      language: "Lingua della pagina", navLabel: "Navigazione principale", tools: "Strumenti", caseStudies: "Casi studio", notes: "Articoli",
      home: "Home", skip: "Vai al contenuto", toc: "Indice", author: "Autore", aboutAuthor: "Informazioni su Ivan Getmanov",
      ctaEyebrow: "Strumento gratuito per browser", ctaTitle: "Prova ChatGPT Session Saver",
      ctaDescription: "Trasforma una conversazione ChatGPT attiva in appunti locali ordinati per domande e risposte.",
      footerContact: "Contatti", footerAbout: "Informazioni sul sito",
      footerAboutText: "Un laboratorio personale di esperimenti, ricerche basate su casi, strumenti e articoli.",
      footerStatus: "Stato", footerStatusText: "Il sito è online e gli articoli vengono pubblicati e aggiornati regolarmente.", openTool: "Apri lo strumento",
    },
  },
  {
    languageTag: "ja", routeSlug: "ja", shortLabel: "JA", nativeName: "日本語",
    ui: {
      language: "ページの言語", navLabel: "メインナビゲーション", tools: "ツール", caseStudies: "事例", notes: "記事",
      home: "ホーム", skip: "本文へ移動", toc: "目次", author: "執筆者", aboutAuthor: "Ivan Getmanov について",
      ctaEyebrow: "無料のブラウザツール", ctaTitle: "ChatGPT Session Saver を試す",
      ctaDescription: "進行中の ChatGPT 会話を、質問と回答が整理されたローカルメモに変換します。",
      footerContact: "お問い合わせ", footerAbout: "このサイトについて",
      footerAboutText: "実験、事例研究、ツール、記事をまとめた個人ラボです。",
      footerStatus: "ステータス", footerStatusText: "サイトは公開中です。記事を継続的に公開・更新しています。", openTool: "ツールを開く",
    },
  },
  {
    languageTag: "ko", routeSlug: "ko", shortLabel: "KO", nativeName: "한국어",
    ui: {
      language: "페이지 언어", navLabel: "주요 탐색", tools: "도구", caseStudies: "사례 연구", notes: "글",
      home: "홈", skip: "본문으로 건너뛰기", toc: "목차", author: "작성자", aboutAuthor: "Ivan Getmanov 소개",
      ctaEyebrow: "무료 브라우저 도구", ctaTitle: "ChatGPT Session Saver 사용해 보기",
      ctaDescription: "현재 열려 있는 ChatGPT 대화를 질문과 답변으로 정리된 로컬 메모로 저장하세요.",
      footerContact: "연락처", footerAbout: "사이트 소개",
      footerAboutText: "실험, 사례 기반 연구, 도구와 글을 다루는 개인 연구실입니다.",
      footerStatus: "상태", footerStatusText: "사이트가 운영 중이며 글을 꾸준히 게시하고 업데이트합니다.", openTool: "도구 열기",
    },
  },
  {
    languageTag: "zh-Hans", routeSlug: "zh-hans", shortLabel: "ZH", nativeName: "简体中文",
    ui: {
      language: "页面语言", navLabel: "主导航", tools: "工具", caseStudies: "案例研究", notes: "文章",
      home: "首页", skip: "跳转到正文", toc: "目录", author: "作者", aboutAuthor: "关于 Ivan Getmanov",
      ctaEyebrow: "免费浏览器工具", ctaTitle: "试用 ChatGPT Session Saver",
      ctaDescription: "将当前 ChatGPT 对话整理为便于查看的本地问答笔记。",
      footerContact: "联系方式", footerAbout: "关于本站",
      footerAboutText: "这是一个分享实验、案例研究、工具和文章的个人工作室。",
      footerStatus: "状态", footerStatusText: "网站已上线，并持续发布和更新文章。", openTool: "打开工具",
    },
  },
];

const PAGES_DIR = join(process.cwd(), "src", "pages");
const LOCALE_BY_ROUTE = new Map(SESSION_SAVER_LOCALES.map((locale) => [locale.routeSlug, locale]));
const DEFAULT_EXCLUDED_NOTE_PATHS = new Set([
  "/notes/b2b-seo-guides-postmortem/",
  "/notes/llm-visible-research/",
]);

function normalizePath(pathname) {
  const path = pathname.startsWith("/") ? pathname : "/" + pathname;
  return path.endsWith("/") ? path : path + "/";
}

function findLocaleAndBasePath(pathname) {
  const path = normalizePath(pathname);
  const firstSegment = path.split("/")[1];
  const localized = LOCALE_BY_ROUTE.get(firstSegment);

  if (localized && localized.routeSlug) {
    const basePath = path.slice(1 + localized.routeSlug.length);
    return { locale: localized, basePath: normalizePath(basePath || "/") };
  }

  return { locale: LOCALE_BY_ROUTE.get(""), basePath: path };
}

function isSupportedResourcePath(basePath) {
  if (basePath.startsWith("/tools/session-saver/")) return true;
  if (basePath.startsWith("/tools/chatgpt-export-reference/")) return true;
  if (basePath === "/notes/") return false;
  if (!basePath.startsWith("/notes/")) return false;
  return !DEFAULT_EXCLUDED_NOTE_PATHS.has(basePath);
}

function hasDynamicCategoryReference(pathname) {
  const { locale, basePath } = findLocaleAndBasePath(pathname);
  const match = basePath.match(
    /^\/tools\/chatgpt-export-reference\/(products|methods)\/([^/]+)\/$/,
  );
  if (!match) return false;

  const profileType = match[1] === "products" ? "product" : "method";
  const slug = match[2];
  const templatePath = locale.routeSlug
    ? "/" + locale.routeSlug + "/tools/chatgpt-export-reference/" + match[1] + "/[slug].astro"
    : "/tools/chatgpt-export-reference/" + match[1] + "/[slug].astro";
  const templateFile = join(PAGES_DIR, templatePath.replace(/^\/+/, ""));
  if (!existsSync(templateFile)) return false;

  const dataFilename = locale.routeSlug
    ? "session-saver-category-reference." + locale.routeSlug + ".json"
    : "session-saver-category-reference.json";
  const dataFile = join(process.cwd(), "src", "data", dataFilename);
  if (!existsSync(dataFile)) return false;

  try {
    const reference = JSON.parse(readFileSync(dataFile, "utf8"));
    return reference.profiles.some(
      (profile) => profile.type === profileType && profile.slug === slug,
    );
  } catch {
    return false;
  }
}

function hasRoutedPage(pathname) {
  const relative = pathname.replace(/^\/+|\/+$/g, "");
  if (!relative) return false;
  const routeBase = join(PAGES_DIR, ...relative.split("/"));
  const candidates = [
    routeBase + ".astro",
    routeBase + ".md",
    routeBase + ".mdx",
    join(routeBase, "index.astro"),
    join(routeBase, "index.md"),
    join(routeBase, "index.mdx"),
  ];
  return candidates.some((candidate) => existsSync(candidate)) || hasDynamicCategoryReference(pathname);
}

export function getSessionSaverPathForLocale(basePath, localeTag) {
  const locale = SESSION_SAVER_LOCALES.find((item) => item.languageTag === localeTag);
  if (!locale) return null;
  const normalizedBasePath = normalizePath(basePath);
  return locale.routeSlug
    ? "/" + locale.routeSlug + normalizedBasePath
    : normalizedBasePath;
}

export function getSessionSaverLocalization(pathname) {
  const { locale, basePath } = findLocaleAndBasePath(pathname);
  if (!isSupportedResourcePath(basePath)) return null;

  const currentPath = normalizePath(pathname);
  if (!hasRoutedPage(currentPath)) return null;

  const availableLocales = SESSION_SAVER_LOCALES
    .filter((candidate) => hasRoutedPage(getSessionSaverPathForLocale(basePath, candidate.languageTag)))
    .map((candidate) => ({
      languageTag: candidate.languageTag,
      routeSlug: candidate.routeSlug,
      shortLabel: candidate.shortLabel,
      nativeName: candidate.nativeName,
      href: getSessionSaverPathForLocale(basePath, candidate.languageTag),
    }));

  const hasTranslations = availableLocales.length > 1;
  const englishPath = getSessionSaverPathForLocale(basePath, "en");
  const alternates = hasTranslations
    ? [
        ...availableLocales.map((item) => ({
          hreflang: item.languageTag,
          href: item.href,
        })),
        ...(availableLocales.some((item) => item.languageTag === "en")
          ? [{ hreflang: "x-default", href: englishPath }]
          : []),
      ]
    : [];

  return {
    locale,
    localeTag: locale.languageTag,
    basePath,
    availableLocales,
    localeLinks: hasTranslations ? availableLocales : [],
    alternates,
    hasTranslations,
    isNote: basePath.startsWith("/notes/"),
  };
}
