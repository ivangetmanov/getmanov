import { defineConfig } from "astro/config";
import mdx from "@astrojs/mdx";
import sitemap from "@astrojs/sitemap";

export default defineConfig({
  site: "https://getmanov.com",
  integrations: [
    mdx(),
    sitemap({
      i18n: {
        defaultLocale: "en",
        locales: {
          en: "en",
          ru: "ru",
          "pt-br": "pt-BR",
          es: "es",
          de: "de",
          fr: "fr",
          it: "it",
          ja: "ja",
          ko: "ko",
          "zh-hans": "zh-Hans",
          sr: "sr-Latn",
          hu: "hu",
          uk: "uk",
        },
      },
    }),
  ],
});
