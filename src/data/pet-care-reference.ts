export type PetCareReferenceLocale = "ru" | "en" | "sr";

type Localized = Record<PetCareReferenceLocale, string>;

export const petCareReferenceCopy: Record<PetCareReferenceLocale, {
  checked: string;
  disclosure: string;
  intro: string;
  formatsTitle: string;
  formats: Array<{ title: string; body: string }>;
  providersTitle: string;
  providerLabels: { format: string; location: string; price: string; conditions: string; availability: string; notChecked: string };
  platformsTitle: string;
  platformsIntro: string;
  linksTitle: string;
  links: Array<{ href: string; label: string }>;
  footer: string;
}> = {
  en: {
    checked: "Provider pages last checked: 2 December 2026.",
    disclosure: "Disclosure: GetManov is one of the providers covered below. It is included under the same headings as the other providers; this guide does not rank providers or verify reviews.",
    intro: "Pet care is easier to compare when the place, amount of human presence, animal group, and price unit are clear. This guide separates visits in your home, care in a sitter’s home, commercial boarding, daytime care, and marketplaces. Public information can change; confirm the arrangement and total price directly before booking.",
    formatsTitle: "Start with the care format",
    formats: [
      { title: "A sitter visits your home", body: "Your pet stays in familiar surroundings. Agree the number and timing of visits, what each visit includes, who has the keys, and how updates will be sent." },
      { title: "Your pet stays in a sitter’s home", body: "This is home boarding. Ask where the pet sleeps, who else lives there, whether other animals will be present, how long the sitter is away, and what happens if plans change." },
      { title: "A commercial hotel or boarding facility", body: "The provider operates a dedicated site. Ask to see the accommodation, learn the admission rules, and clarify supervision, separation, feeding, add-ons, and emergency arrangements." },
      { title: "Dog daycare", body: "Daytime care ends with collection; it is not overnight boarding. Ask about the group size, rest periods, introductions, pickup times, and what the day’s fee covers." },
      { title: "Veterinary-associated boarding", body: "A clinic or veterinary practice may also offer boarding. Association with a veterinary provider does not by itself establish that a veterinarian is on site or supervising pets throughout a stay; ask directly." },
      { title: "Marketplaces and classified ads", body: "These help you find providers, but the platform is not necessarily the carer. Check each profile’s service format, identity, terms, and current availability." },
    ],
    providersTitle: "Local providers and published facts",
    providerLabels: { format: "Format and pets", location: "Location / service area", price: "Published prices", conditions: "Admission, supervision and updates", availability: "Availability", notChecked: "Not stated on the checked source or not checked." },
    platformsTitle: "Places to discover more providers",
    platformsIntro: "These are directories or booking platforms, not endorsements and not care providers. Fees, contact rules, and listing visibility differ.",
    linksTitle: "Compare arrangements on GetManov",
    links: [
      { href: "/en/novi-sad/pet-sitting/home-visits/", label: "Home visits in Novi Sad" },
      { href: "/en/novi-sad/pet-sitting/", label: "Home boarding in Petrovaradin" },
      { href: "/en/novi-sad/pet-sitting/prices/", label: "Published local price examples" },
      { href: "/en/novi-sad/pet-sitting/pet-sitter-vs-boarding/", label: "Visits, boarding, or a pet hotel?" },
      { href: "/en/novi-sad/pet-sitting/how-to-choose-a-pet-sitter/", label: "Questions to ask before booking" },
      { href: "/en/novi-sad/pet-sitting/pet-care-handoff-checklist/", label: "Owner-to-sitter handoff checklist" },
    ],
    footer: "This is a source-led local reference, not a ranking. “Not stated” means the checked public page did not establish the detail; it does not mean the provider does not offer it. Availability was not checked.",
  },
  ru: {
    checked: "Страницы исполнителей проверены 2 декабря 2026 года.",
    disclosure: "Раскрытие информации: GetManov — один из исполнителей, включённых в обзор. Для него использованы те же критерии, что и для остальных; это не рейтинг и не проверка отзывов.",
    intro: "Сравнивать услуги проще, если понятно, где будет питомец, сколько времени рядом будет человек, будут ли другие животные и в каких единицах указана цена. Здесь отдельно описаны визиты домой, передержка у ситтера, гостиницы и пансионы, дневной присмотр и площадки для поиска. Информация на сайтах меняется: до бронирования уточните условия и итоговую стоимость напрямую.",
    formatsTitle: "Сначала выберите формат ухода",
    formats: [
      { title: "Ситтер приезжает к вам домой", body: "Питомец остаётся в знакомой обстановке. Заранее согласуйте число и время визитов, задачи каждого визита, передачу ключей и формат отчёта." },
      { title: "Питомец живёт у ситтера", body: "Это домашняя передержка. Уточните, где будет спать питомец, кто ещё живёт в доме, будут ли другие животные, сколько времени ситтер отсутствует и что произойдёт при изменении планов." },
      { title: "Зоогостиница или коммерческий пансион", body: "Исполнитель принимает животных в отдельном объекте. Посмотрите помещение, узнайте правила приёма и обсудите присмотр, разделение животных, кормление, доплаты и действия при экстренной ситуации." },
      { title: "Дневной присмотр за собакой", body: "Питомца забирают в конце дня; это не ночная передержка. Уточните размер группы, время отдыха, знакомство собак, время выдачи и что входит в дневную цену." },
      { title: "Передержка при ветеринарной клинике", body: "Клиника или ветеринарная практика может также принимать животных на передержку. Связь с ветеринарной организацией сама по себе не подтверждает, что ветеринар будет находиться на месте или наблюдать питомцев всё время; спросите об этом напрямую." },
      { title: "Маркетплейсы и объявления", body: "На таких площадках можно найти исполнителя, но сама площадка не обязательно ухаживает за животным. Проверяйте формат услуги, данные конкретного человека, правила платформы и актуальную доступность." },
    ],
    providersTitle: "Местные исполнители и опубликованные сведения",
    providerLabels: { format: "Формат и питомцы", location: "Место / зона выезда", price: "Опубликованные цены", conditions: "Приём, присмотр и отчёты", availability: "Доступность", notChecked: "На проверенной странице не указано или не проверено." },
    platformsTitle: "Где искать других исполнителей",
    platformsIntro: "Это каталоги, доски объявлений или сервисы бронирования, а не рекомендации и не сами исполнители. Условия оплаты, связи и публикации отличаются.",
    linksTitle: "Сравните форматы на GetManov",
    links: [
      { href: "/ru/novi-sad/pet-sitting/home-visits/", label: "Визиты к питомцу домой в Нови-Саде" },
      { href: "/ru/novi-sad/pet-sitting/", label: "Домашняя передержка в Петроварадине" },
      { href: "/ru/novi-sad/pet-sitting/prices/", label: "Примеры опубликованных цен" },
      { href: "/ru/novi-sad/pet-sitting/pet-sitter-vs-boarding/", label: "Визиты, передержка или гостиница?" },
      { href: "/ru/novi-sad/pet-sitting/how-to-choose-a-pet-sitter/", label: "Что спросить перед бронированием" },
      { href: "/ru/novi-sad/pet-sitting/pet-care-handoff-checklist/", label: "Памятка для передачи ухода" },
    ],
    footer: "Это местный обзор с указанием источников, а не рейтинг. «Не указано» означает, что деталь не подтверждена проверенной публичной страницей; это не значит, что исполнитель не оказывает такую услугу. Доступность не проверялась.",
  },
  sr: {
    checked: "Stranice pružalaca proverene su 2. decembra 2026.",
    disclosure: "Napomena: GetManov je jedan od pružalaca prikazanih u ovom pregledu. Primenićemo iste kriterijume kao za ostale; ovo nije rang-lista niti provera recenzija.",
    intro: "Ponude je lakše uporediti kada znate gde ljubimac boravi, koliko je čovek prisutan, da li ima drugih životinja i na koju jedinicu se cena odnosi. Ovde su odvojeni kućni obilasci, čuvanje u domu pet sittera, hoteli i pansioni, dnevni boravak i platforme za pronalaženje čuvara. Javni podaci se menjaju: pre rezervacije direktno proverite uslove i ukupnu cenu.",
    formatsTitle: "Najpre izaberite način čuvanja",
    formats: [
      { title: "Pet sitter dolazi u vaš dom", body: "Ljubimac ostaje u poznatom prostoru. Dogovorite broj i vreme poseta, šta svaka obuhvata, predaju ključeva i način slanja izveštaja." },
      { title: "Ljubimac boravi u domu pet sittera", body: "To je čuvanje u domu čuvara. Pitajte gde ljubimac spava, ko još živi u domaćinstvu, da li će biti drugih životinja, koliko dugo čuvar odsustvuje i šta se dešava ako se plan promeni." },
      { title: "Komercijalni hotel ili pansion", body: "Pružalac čuva ljubimce u namenskom objektu. Pogledajte smeštaj, proverite uslove prijema i pitajte za nadzor, razdvajanje, ishranu, doplate i postupak u hitnoj situaciji." },
      { title: "Dnevni boravak za pse", body: "Pas dolazi tokom dana i preuzima se u dogovoreno vreme; to nije noćno čuvanje. Pitajte za veličinu grupe, odmor, upoznavanje pasa, preuzimanje i šta ulazi u dnevnu cenu." },
      { title: "Čuvanje povezano sa veterinarskom praksom", body: "Veterinarska ambulanta ili praksa može nuditi i čuvanje. Ta veza sama po sebi ne potvrđuje da je veterinar prisutan ili nadzire ljubimce tokom celog boravka; proverite direktno." },
      { title: "Platforme i oglasi", body: "Na njima možete pronaći pružaoce, ali sama platforma ne mora da čuva ljubimce. Proverite format usluge, identitet osobe, pravila platforme i trenutnu dostupnost." },
    ],
    providersTitle: "Lokalni pružaoci i objavljene informacije",
    providerLabels: { format: "Format i ljubimci", location: "Lokacija / zona obilazaka", price: "Objavljene cene", conditions: "Prijem, nadzor i izveštaji", availability: "Dostupnost", notChecked: "Nije navedeno na proverenom izvoru ili nije provereno." },
    platformsTitle: "Gde možete pronaći još pružalaca",
    platformsIntro: "Ovo su katalozi, oglasnici ili platforme za rezervaciju, a ne preporuke niti pružaoci nege. Razlikuju se po provizijama, kontaktu i pravilima objavljivanja.",
    linksTitle: "Uporedite načine čuvanja na GetManov sajtu",
    links: [
      { href: "/sr/novi-sad/pet-sitting/home-visits/", label: "Kućni obilasci u Novom Sadu" },
      { href: "/sr/novi-sad/pet-sitting/", label: "Čuvanje u domu u Petrovaradinu" },
      { href: "/sr/novi-sad/pet-sitting/prices/", label: "Primeri objavljenih cena" },
      { href: "/sr/novi-sad/pet-sitting/pet-sitter-vs-boarding/", label: "Obilasci, čuvanje ili hotel?" },
      { href: "/sr/novi-sad/pet-sitting/how-to-choose-a-pet-sitter/", label: "Pitanja pre rezervacije" },
      { href: "/sr/novi-sad/pet-sitting/pet-care-handoff-checklist/", label: "Spisak za predaju brige" },
    ],
    footer: "Ovo je lokalni pregled sa izvorima, a ne rang-lista. „Nije navedeno“ znači da detalj nije potvrđen na provernoj javnoj stranici; ne znači da pružalac tu uslugu ne nudi. Dostupnost nije proverena.",
  },
};

export const petCareReferenceProviders: Array<{
  id: string;
  name: string;
  disclosure?: boolean;
  format: Localized;
  location: Localized;
  price: Localized;
  conditions: Localized;
  availability: Localized;
  sources: Array<{ label: Localized; href: string }>;
}> = [
  {
    id: "getmanov",
    name: "GetManov",
    disclosure: true,
    format: {
      en: "Home visits for cats and dogs, plus home boarding in the sitters’ home.",
      ru: "Визиты к кошкам и собакам домой, а также домашняя передержка у ситтеров.",
      sr: "Kućni obilasci mačaka i pasa i čuvanje ljubimaca u domu pet sittera.",
    },
    location: {
      en: "Visits in the mapped Novi Sad and Petrovaradin service area; home boarding in Petrovaradin. No street address is published here.",
      ru: "Визиты — по отмеченной на карте зоне Нови-Сада и Петроварадина; домашняя передержка — в Петроварадине. Уличный адрес здесь не публикуется.",
      sr: "Obilasci su u označenoj zoni Novog Sada i Petrovaradina; kućno čuvanje je u Petrovaradinu. Ulična adresa se ovde ne objavljuje.",
    },
    price: {
      en: "Home visit: 1,500 RSD in the green zone; the yellow zone adds 500 RSD per visit. A dog visit including a 30-minute walk is 2,000 RSD before any zone surcharge. Home boarding: 2,000 RSD/day for one pet for 1–3 days, 1,500 for 4–13 days; 14+ days by arrangement. Two pets from the same household: 3,000 RSD/day for 1–3 days or 2,500 for 4–13 days; 14+ by arrangement.",
      ru: "Визит: 1 500 RSD в зелёной зоне; в жёлтой зоне добавляется 500 RSD за визит. Визит к собаке с прогулкой 30 минут стоит 2 000 RSD до возможной доплаты за зону. Домашняя передержка одного питомца: 2 000 RSD/день на 1–3 дня, 1 500 на 4–13; от 14 дней — по договорённости. Два питомца из одной семьи: 3 000 RSD/день на 1–3 дня или 2 500 на 4–13; от 14 дней — по договорённости.",
      sr: "Poseta: 1.500 RSD u zelenoj zoni; u žutoj se dodaje 500 RSD po poseti. Poseta psu sa šetnjom od 30 minuta košta 2.000 RSD pre eventualne doplate za zonu. Kućno čuvanje jednog ljubimca: 2.000 RSD/dan za 1–3 dana, 1.500 za 4–13; 14+ dana po dogovoru. Dva ljubimca iz istog domaćinstva: 3.000 RSD/dan za 1–3 dana ili 2.500 za 4–13; 14+ dana po dogovoru.",
    },
    conditions: {
      en: "Visits usually last 30–60 minutes; one, two, or three visits per day can be arranged; up to three pets at one address are included at the standard visit price. Photos, videos, and an update follow every visit. A visit with a dog walk is not a separately priced walk-only service. Home boarding takes place in the providers’ Petrovaradin home; no more than two guest pets from the same household are accepted, and pets from different households are not combined.",
      ru: "Обычный визит длится 30–60 минут; можно договориться об одном, двух или трёх визитах в день; стандартная цена включает до трёх питомцев по одному адресу. После каждого визита отправляются фото, видео и сообщение о питомце и сделанном. Визит с прогулкой не является отдельно тарифицируемой услугой выгула. Домашняя передержка проходит в доме ситтеров в Петроварадине: принимаются не более двух питомцев из одной семьи; животных из разных семей вместе не размещают.",
      sr: "Poseta obično traje 30–60 minuta; mogu se dogovoriti jedan, dva ili tri dolaska dnevno; standardna cena obuhvata do tri ljubimca na istoj adresi. Posle svake posete šalju se fotografije, video-snimci i izveštaj. Poseta sa šetnjom nije zasebna usluga šetanja. Kućno čuvanje se odvija u domu pružalaca u Petrovaradinu: primaju se najviše dva ljubimca iz istog domaćinstva, a ljubimci iz različitih domaćinstava se ne spajaju.",
    },
    availability: { en: "Not checked.", ru: "Не проверялась.", sr: "Nije proverena." },
    sources: [
      { label: { en: "Home visits and service map", ru: "Визиты домой и карта зоны", sr: "Kućni obilasci i mapa zone" }, href: "/en/novi-sad/pet-sitting/home-visits/" },
      { label: { en: "Boarding and prices", ru: "Передержка и цены", sr: "Čuvanje i cene" }, href: "/en/novi-sad/pet-sitting/prices/" },
    ],
  },
  {
    id: "cat-place",
    name: "Cat Place",
    format: {
      en: "Cat hotel and cat visits at the owner’s home.",
      ru: "Гостиница для кошек и визиты к кошке дома у владельца.",
      sr: "Hotel za mačke i obilasci mačaka u domu vlasnika.",
    },
    location: { en: "Novi Sad; the site publishes a city address and contact details.", ru: "Нови-Сад; на сайте опубликованы городской адрес и контакты.", sr: "Novi Sad; sajt objavljuje gradsku adresu i kontakt." },
    price: {
      en: "2026 hotel rates vary by season: shared room 1,200–1,500 RSD/night, individual room 2,000–2,500, premium suite 2,500–3,200. Home visits: 1,500 / 2,000 / 2,200 / 2,500 RSD for one visit by zone; two visits in one day are listed at 2,500 / 3,000 / 3,200 / 3,500 RSD. Food, therapy, and transport can be extra. The site says the zone map is awaiting a 2026 update; confirm your address and dates directly.",
      ru: "В прайсе на 2026 год цена гостиницы зависит от сезона: общая комната — 1 200–1 500 RSD/ночь, индивидуальная — 2 000–2 500, premium-апартамент — 2 500–3 200. Домашние визиты: 1 500 / 2 000 / 2 200 / 2 500 RSD за один визит по зонам; два визита за день — 2 500 / 3 000 / 3 200 / 3 500 RSD. Питание, терапия и перевозка могут оплачиваться отдельно. На сайте сказано, что карту зон ещё обновляют на 2026 год; уточните адрес и даты напрямую.",
      sr: "Cene hotela za 2026. zavise od sezone: zajednička soba 1.200–1.500 RSD/noć, individualna 2.000–2.500, premium apartman 2.500–3.200. Kućni obilasci: 1.500 / 2.000 / 2.200 / 2.500 RSD za jednu posetu po zonama; dve posete u jednom danu navedene su kao 2.500 / 3.000 / 3.200 / 3.500 RSD. Hrana, terapija i prevoz mogu biti dodatni trošak. Sajt navodi da se mapa zona još ažurira za 2026; adresu i datume proverite direktno.",
    },
    conditions: {
      en: "The price page describes room types and seasonal periods. Its map was marked as awaiting a 2026 update. Admission details are on a separate terms page. An after-visit photo/video arrangement and hotel supervision schedule are not stated on the checked price page.",
      ru: "В прайсе указаны типы размещения и сезонные периоды. Карта зон отмечена как ожидающая обновления на 2026 год. Условия приёма размещены отдельно. Формат фото- и видеоотчётов после визита и график присмотра в гостинице на проверенной странице цен не указаны.",
      sr: "Cenovnik navodi vrste smeštaja i sezonske periode. Na stranici piše da mapa još čeka ažuriranje za 2026. Uslovi prijema su na posebnoj stranici. Izveštaji fotografijama i video-snimcima posle obilaska i raspored nadzora u hotelu nisu navedeni na proverenom cenovniku.",
    },
    availability: { en: "Not checked.", ru: "Не проверялась.", sr: "Nije proverena." },
    sources: [
      { label: { en: "Official 2026 price list", ru: "Официальный прайс на 2026 год", sr: "Zvanični cenovnik za 2026." }, href: "https://www.catplace.rs/cenovnik/" },
      { label: { en: "Hotel admission conditions", ru: "Условия приёма в гостиницу", sr: "Uslovi prijema u hotel" }, href: "https://www.catplace.rs/uslovi-za-hotel/" },
    ],
  },
  {
    id: "aristocat",
    name: "AristoCat",
    format: { en: "Cat-only hotel with standard and luxury apartments; the price page also lists cat visits at home.", ru: "Гостиница только для кошек со стандартными и luxury-апартаментами; в прайсе также указаны визиты к кошке домой.", sr: "Hotel isključivo za mačke sa standardnim i luxury apartmanima; cenovnik navodi i obilaske mačaka kod kuće." },
    location: { en: "Novi Sad; public site and contacts identify the city.", ru: "Нови-Сад; на сайте и в контактах указан город.", sr: "Novi Sad; sajt i kontakt navode grad." },
    price: {
      en: "Published cat-hotel rates: standard 1,000 RSD/night (900 for 16–30 nights; 800 for more than 30) and luxury 2,000 RSD/night (1,800 for 16–30; 1,600 for more than 30). A second cat in one luxury apartment is listed at 1,300 RSD/night. Home visits are listed as transport plus 500 RSD. Check current terms and add-ons on its price page.",
      ru: "Опубликованные тарифы гостиницы: стандарт — 1 000 RSD/ночь (900 при сроке 16–30 ночей, 800 — более 30), luxury — 2 000 RSD/ночь (1 800 при 16–30 ночах, 1 600 — более 30). Вторую кошку в одном luxury-апартаменте указывают по 1 300 RSD/ночь. Визит домой указан как перевозка плюс 500 RSD. Актуальные условия и доплаты смотрите в прайсе.",
      sr: "Objavljene cene hotela: standardni apartman 1.000 RSD/noć (900 za 16–30 noći; 800 za više od 30) i luxury 2.000 RSD/noć (1.800 za 16–30; 1.600 za više od 30). Druga mačka u jednom luxury apartmanu navedena je po 1.300 RSD/noć. Kućni obilazak je naveden kao prevoz plus 500 RSD. Proverite važeće uslove i doplate u cenovniku.",
    },
    conditions: {
      en: "The site describes individual cat apartments, 24/7 camera monitoring, and no mixing cats without the owner’s consent. Food is not included; the owner supplies it. The hotel’s admission page lists health-document requirements; check them with the provider and your veterinarian. A routine owner-update schedule is not stated.",
      ru: "Сайт описывает отдельные кошачьи апартаменты, видеонаблюдение 24/7 и отсутствие контакта кошек без согласия владельца. Корм не входит в цену — его приносит владелец. На странице условий приёма перечислены требования к документам о здоровье; уточните их у исполнителя и ветеринара. Регулярный график отчётов владельцу не указан.",
      sr: "Sajt opisuje zasebne apartmane, video-nadzor 24/7 i to da se mačke ne mešaju bez saglasnosti vlasnika. Hrana nije uključena; vlasnik je donosi. Stranica o prijemu navodi zdravstvenu dokumentaciju; uslove proverite sa pružaocem i veterinarom. Redovan raspored obaveštavanja vlasnika nije naveden.",
    },
    availability: { en: "Not checked.", ru: "Не проверялась.", sr: "Nije proverena." },
    sources: [
      { label: { en: "Official prices", ru: "Официальный прайс", sr: "Zvanični cenovnik" }, href: "https://www.aristocat.rs/sr/cenovnik" },
      { label: { en: "About and hotel conditions", ru: "О гостинице и условиях", sr: "O hotelu i uslovima" }, href: "https://www.aristocat.rs/sr/o_nama" },
    ],
  },
  {
    id: "darvin",
    name: "Darvin",
    format: { en: "Veterinary practice with published cat and dog boarding services; veterinary presence during boarding is not established by the checked pages.", ru: "Ветеринарная практика с опубликованными услугами передержки кошек и собак; проверенные страницы не подтверждают присутствие ветеринара во время передержки.", sr: "Veterinarska ordinacija sa objavljenim čuvanjem mačaka i pasa; proverene stranice ne potvrđuju prisustvo veterinara tokom boravka." },
    location: { en: "The public cat-boarding page names Kaće Dejanović 12, Novi Sad. Confirm the current handoff arrangement directly.", ru: "На публичной странице кошачьего пансиона указан адрес Kaće Dejanović 12, Novi Sad. Актуальный порядок передачи питомца уточните напрямую.", sr: "Javna stranica pansiona za mačke navodi Kaće Dejanović 12, Novi Sad. Aktuelnu predaju ljubimca proverite direktno." },
    price: {
      en: "The dedicated Russian cat page lists 1,000 RSD/night; the Serbian cat page lists 1,200 RSD/night. Both list 24,000 RSD/month for stays of 30+ days. The nightly discrepancy remains unresolved; ask Darvin which rate applies. Dog rates and final billing should also be reconfirmed.",
      ru: "Русская страница о кошках указывает 1 000 RSD/ночь, сербская — 1 200 RSD/ночь. На обеих указано 24 000 RSD/месяц при сроке от 30 дней. Расхождение не устранено: уточните у Darvin действующую цену. Тарифы для собак и итоговый расчёт также стоит подтвердить.",
      sr: "Posebna stranica na ruskom za mačke navodi 1.000 RSD/noć, a stranica na srpskom 1.200 RSD/noć. Obe navode 24.000 RSD mesečno za boravak od 30 ili više dana. Razlika nije razrešena: pitajte Darvin koja cena važi. Ponovo proverite i cenu za pse i konačan obračun.",
    },
    conditions: {
      en: "Cats stay in separate enclosures unless the owner requests shared accommodation for cats from the same home. The page lists parasite treatment, vaccination, and negative FeLV/FIV/FCoV test requirements. Darvin says staff monitor cats throughout the stay and its veterinary team is immediately available if a health problem arises; it does not say a veterinarian is continuously on site. Owners bring food. Pickup after 14:00 on the last day counts as an additional night. No routine photo/video update schedule was found.",
      ru: "Кошки живут отдельно, кроме питомцев из одного дома, для которых владелец просит совместное размещение. На странице перечислены требования к обработке от паразитов, вакцинации и отрицательным тестам FeLV/FIV/FCoV. Darvin сообщает, что сотрудники постоянно наблюдают за кошками, а ветеринарная команда готова сразу помочь при проблеме со здоровьем; о постоянном присутствии ветеринара на месте не сказано. Корм приносит владелец. Если забрать кошку после 14:00 в последний день, начисляется ещё одна ночь. Регулярный график фото- и видеоотчётов не найден.",
      sr: "Mačke borave odvojeno, osim ako vlasnik traži zajednički smeštaj za mačke iz istog domaćinstva. Stranica navodi uslove za zaštitu od parazita, vakcinaciju i negativne FeLV/FIV/FCoV testove. Darvin kaže da osoblje prati mačke tokom boravka i da je veterinarski tim odmah na raspolaganju u slučaju zdravstvenog problema; ne navodi da je veterinar stalno prisutan u objektu. Vlasnik donosi hranu. Preuzimanje posle 14 časova poslednjeg dana računa se kao dodatno noćenje. Redovan raspored fotografija/video-izveštaja nije naveden.",
    },
    availability: { en: "Not checked.", ru: "Не проверялась.", sr: "Nije proverena." },
    sources: [
      { label: { en: "Russian cat boarding page", ru: "Страница о кошачьей передержке на русском", sr: "Stranica o pansionu za mačke na ruskom" }, href: "https://darvin.rs/ru/пансион-для-кошек/" },
      { label: { en: "Serbian cat boarding page", ru: "Страница о кошачьей передержке на сербском", sr: "Stranica o pansionu za mačke na srpskom" }, href: "https://darvin.rs/pansion-za-macke-novi-sad/" },
      { label: { en: "General services and prices", ru: "Общие услуги и цены", sr: "Opšte usluge i cene" }, href: "https://darvin.rs/usluge-i-cene/" },
    ],
  },
  {
    id: "dog-house",
    name: "Dog House",
    format: { en: "Dog boarding, daycare, behaviour work, and training at a dog centre; the site also presents a veterinary practice.", ru: "Передержка собак, дневной присмотр, работа с поведением и обучение в центре для собак; сайт также представляет ветеринарную практику.", sr: "Pansion za pse, dnevni boravak, rad na ponašanju i obuka u centru za pse; sajt predstavlja i veterinarsku ambulantu." },
    location: { en: "The boarding page names Dalmatinska 31, while the shared contact section names Ćirila i Metodija 88 for Vet House and Dog House contacts. Confirm the current drop-off location before visiting.", ru: "На странице передержки указан адрес Dalmatinska 31, а в общем блоке контактов для Vet House и Dog House — Ćirila i Metodija 88. Перед визитом уточните действующее место передачи питомца.", sr: "Stranica pansiona navodi Dalmatinsku 31, a zajednički kontakt-deo navodi Ćirila i Metodija 88 za Vet House i Dog House. Pre dolaska proverite gde se ljubimac trenutno predaje." },
    price: { en: "No boarding or daycare price was stated on the checked official service page.", ru: "На проверенной официальной странице услуг не указана цена передержки или дневного присмотра.", sr: "Na proverenoј zvaničnoj stranici usluga nije navedena cena pansiona ili dnevnog boravka." },
    conditions: {
      en: "The site describes indoor stays, a sleeping room, play and activity space, a large yard, small boarding capacity, and 24-hour supervision. It says a veterinary clinic is within the facility; the page does not say a vet supervises each boarding stay. Photo/video updates are not stated.",
      ru: "На сайте описаны проживание в помещении, комната для сна, зона игр и активности, большой двор, небольшая вместимость пансиона и круглосуточный присмотр. Также сказано, что в объекте есть ветеринарная амбулатория; страница не утверждает, что ветеринар наблюдает за каждым питомцем во время передержки. Фото- и видеоотчёты не указаны.",
      sr: "Sajt opisuje boravak u zatvorenom, sobu za spavanje, prostor za igru i aktivnost, veliko dvorište, mali kapacitet pansiona i nadzor 24 sata. Navodi i veterinarsku ambulantu u objektu; ne navodi da veterinar nadzire svakog ljubimca tokom boravka. Fotografije i video-izveštaji nisu navedeni.",
    },
    availability: { en: "Not checked.", ru: "Не проверялась.", sr: "Nije proverena." },
    sources: [{ label: { en: "Official dog-centre service page", ru: "Официальная страница центра для собак", sr: "Zvanična stranica centra za pse" }, href: "https://www.doghouse.rs/doghouse.html" }],
  },
  {
    id: "fancy-dog-hotel",
    name: "Fancy Dog Hotel",
    format: { en: "Dog hotel and daycare in Novi Sad, exclusively for small breeds.", ru: "Гостиница и дневной присмотр для собак в Нови-Саде; принимает только небольшие породы.", sr: "Hotel i dnevni boravak za pse u Novom Sadu, isključivo za male rase." },
    location: { en: "Doža Đerđa 62, Grbavica, Novi Sad; the provider publishes this address and phone on its contact page.", ru: "Doža Đerđa 62, Grbavica, Novi Sad; адрес и телефон опубликованы на странице контактов.", sr: "Doža Đerđa 62, Grbavica, Novi Sad; adresa i telefon objavljeni su na kontakt-stranici." },
    price: { en: "A numeric boarding/daycare rate was not stated on the checked public service pages.", ru: "На проверенных публичных страницах услуг не указана числовая цена передержки или дневного присмотра.", sr: "Na proveravanim javnim stranicama usluga nije navedena brojčana cena pansiona ili dnevnog boravka." },
    conditions: { en: "The site advertises 24/7 supervision, but the checked pages do not explain the staffing arrangement. They describe hourly, daily, and monthly stay options; booking and the numeric rate are arranged directly. Admission details and owner-update frequency are not stated on the checked pages.", ru: "Сайт заявляет о присмотре 24/7, но проверенные страницы не объясняют график присутствия сотрудников. Указаны варианты размещения по часам, дням и месяцам; бронирование и числовую цену согласуют напрямую. Условия приёма и частота отчётов владельцу на проверенных страницах не указаны.", sr: "Sajt navodi nadzor 24/7, ali proverene stranice ne objašnjavaju raspored prisustva osoblja. Opisani su boravak po satu, danu i mesecu; rezervacija i konkretna cena dogovaraju se direktno. Uslovi prijema i učestalost izveštavanja vlasnika nisu navedeni na proveravanim stranicama." },
    availability: { en: "Not checked.", ru: "Не проверялась.", sr: "Nije proverena." },
    sources: [
      { label: { en: "Official hotel and daycare page", ru: "Официальная страница гостиницы и дневного присмотра", sr: "Zvanična stranica hotela i dnevnog boravka" }, href: "https://fancydoghotel.com/cuvanje-pasa-novi-sad.html" },
      { label: { en: "Official contact page", ru: "Официальные контакты", sr: "Zvanični kontakt" }, href: "https://fancydoghotel.com/kontakt.html" },
    ],
  },
  {
    id: "dogs-empire",
    name: "Dogs Empire",
    format: { en: "Dog hotel, daytime care, grooming, birthday events, and pet taxi; the current price list is specifically for small breeds.", ru: "Гостиница для собак, дневной присмотр, груминг, праздники и pet taxi; актуальный прайс предназначен для небольших пород.", sr: "Hotel za pse, dnevni boravak, grooming, proslave i pet taxi; aktuelni cenovnik odnosi se na male rase." },
    location: { en: "Novi Sad; the public reservation page lists Igmanska 2.", ru: "Нови-Сад; на публичной странице бронирования указан адрес Igmanska 2.", sr: "Novi Sad; javna stranica za rezervacije navodi adresu Igmanska 2." },
    price: { en: "The official small-breed price list shows daycare at 1,200 RSD/day. Boarding is 2,200 RSD/night for 1–3 nights, 2,000 for 4–10, and 1,900 for 11–15; stays over 15 nights have 1,900 (with a 5% discount and bath/grooming) or 1,800 (10% discount) options. Holidays are 3,000/night. Confirm the selected package and extras directly.", ru: "В официальном прайсе для небольших пород дневной присмотр стоит 1 200 RSD/день. Передержка: 2 200 RSD/ночь на 1–3 ночи, 2 000 — на 4–10, 1 900 — на 11–15; при сроке свыше 15 ночей указаны варианты 1 900 (скидка 5% и купание/груминг) или 1 800 (скидка 10%). В праздники — 3 000/ночь. Уточните напрямую выбранный пакет и доплаты.", sr: "Zvanični cenovnik za male rase navodi dnevni boravak po ceni od 1.200 RSD/dan. Pansion: 2.200 RSD/noć za 1–3 noći, 2.000 za 4–10 i 1.900 za 11–15; za više od 15 noći navedene su opcije 1.900 (popust 5% i kupanje/grooming) ili 1.800 (popust 10%). Praznična cena je 3.000/noć. Direktno proverite izabrani paket i dodatke." },
    conditions: { en: "The official site says owners can view a live stream from four cameras, two indoors and two in the yard. This is camera access, not a stated staff-supervision schedule. The checked price list is for small breeds and was updated 9 June 2026; arrival, pickup, holiday, duration, and multi-dog terms are listed there. Other owner-update arrangements are not stated.", ru: "На официальном сайте сказано, что владельцы могут смотреть трансляцию с четырёх камер: двух внутри и двух во дворе. Это доступ к видео, а не опубликованный график присутствия сотрудников. Прайс для небольших пород обновлён 9 июня 2026 года; в нём указаны условия по времени приёма и выдачи, праздникам, сроку и нескольким собакам. Другие варианты отчётов владельцу не указаны.", sr: "Zvanični sajt navodi prenos sa četiri kamere, dve unutra i dve u dvorištu. To je pristup kamerama, a ne objavljen raspored prisustva osoblja. Cenovnik za male rase ažuriran je 9. juna 2026; navodi uslove za dolazak i preuzimanje, praznike, trajanje i više pasa. Drugi načini izveštavanja vlasnika nisu navedeni." },
    availability: { en: "Not checked.", ru: "Не проверялась.", sr: "Nije proverena." },
    sources: [
      { label: { en: "Official services", ru: "Официальные услуги", sr: "Zvanične usluge" }, href: "https://www.hotelzapsens.rs/usluge/" },
      { label: { en: "Price list", ru: "Прайс", sr: "Cenovnik" }, href: "https://www.hotelzapsens.rs/cenovnik/" },
      { label: { en: "Live-stream description", ru: "Описание видеотрансляции", sr: "Opis video-prenosa" }, href: "https://www.hotelzapsens.rs/" },
    ],
  },
];

export const petCareDiscoveryPlatforms: Array<{ name: string; copy: Localized; href: string }> = [
  {
    name: "PansionZaLjubimce",
    copy: { en: "Serbian directory connecting owners to sitters and facilities; its pet-sitter form says posting is free and immediately public. Providers and owners make arrangements directly.", ru: "Сербский каталог ситтеров и пансионов; форма для ситтера указывает бесплатную и сразу публичную публикацию. Владелец и исполнитель договариваются напрямую.", sr: "Srpski katalog koji povezuje vlasnike sa pet sitterima i pansionima; formular za čuvare navodi besplatnu i odmah javnu objavu. Vlasnik i pružalac dogovor prave direktno." },
    href: "https://pansionzaljubimce.com/postani-pet-sitter/",
  },
  {
    name: "PetBacker",
    copy: { en: "Booking marketplace. Provider signup is free; its help page states a 15–25% service fee per booking and prohibits taking customers or payment off-platform.", ru: "Площадка для бронирования. Регистрация исполнителя бесплатна; справка указывает комиссию 15–25% за бронирование и запрещает переводить клиентов или оплату за пределы платформы.", sr: "Platforma za rezervacije. Registracija pružaoca je besplatna; centar za pomoć navodi proviziju od 15–25% po rezervaciji i zabranjuje prebacivanje klijenata ili plaćanja van platforme." },
    href: "https://www.petbacker.com/help-center/pet-service-providers/how-much-does-it-cost-to-be-a-pet-sitter",
  },
  {
    name: "Animalty",
    copy: { en: "Booking app/marketplace with Novi Sad pages. Sitters set individual prices; its Serbian pricing page publishes indicative euro ranges, not a quote for a named sitter. Caregiver-specific fees and local availability should be confirmed before applying.", ru: "Приложение и площадка бронирования с разделом для Нови-Сада. Ситтеры устанавливают цены сами; сербская страница публикует ориентировочные диапазоны в евро, а не цену конкретного ситтера. Комиссию и доступность исполнителей нужно уточнить до регистрации.", sr: "Aplikacija i platforma za rezervacije sa stranicama za Novi Sad. Siteri sami određuju cene; srpska stranica navodi okvirne raspone u evrima, ne ponudu određenog sittera. Proviziju i dostupnost proverite pre prijave." },
    href: "https://animalty.app/sr/pricing",
  },
  {
    name: "PetPlanet.rs",
    copy: { en: "Pet-services directory. Its terms say business profiles may include location and other submitted details; the checked pages did not establish an address-hidden home-service listing option.", ru: "Каталог услуг для животных. По правилам профили могут показывать местоположение и другие переданные данные; на проверенных страницах не удалось подтвердить возможность скрыть адрес домашнего сервиса.", sr: "Katalog pet usluga. Uslovi navode da poslovni profili mogu da prikažu lokaciju i dostavljene podatke; na proverenim stranicama nije potvrđena mogućnost skrivanja kućne adrese." },
    href: "https://www.petplanet.rs/uslovi-koriscenja",
  },
  {
    name: "Serbito",
    copy: { en: "Free classified ads searchable in Serbian, Russian, and English. A seller page and a public contact are supported; the listing form’s external website-link field was not verified. Ads can be found by search in Serbian, Russian, and English; whether ad copy is translated was not established on the public posting page.", ru: "Бесплатные объявления с поиском на сербском, русском и английском. Поддерживаются страница продавца и публичный контакт; отдельное поле внешней ссылки в объявлении не подтверждено. Объявления можно искать на сербском, русском и английском; перевод текста объявления не подтверждён публичной инструкцией по размещению.", sr: "Besplatni oglasi sa pretragom na srpskom, ruskom i engleskom. Podržani su stranica prodavca i javni kontakt; polje za eksterni sajt u oglasu nije potvrđeno. Oglasi mogu da se pronađu pretragom na srpskom, ruskom i engleskom; javno uputstvo za objavu ne potvrđuje prevod teksta oglasa." },
    href: "https://serbito.rs/en/features/",
  },
  {
    name: "Poisk.rs",
    copy: { en: "A current public Novi Sad pet-sitting offer is visible. Listing fees, required fields, and website-link rules were not established from the checked pages; treat individual posts as unverified offers.", ru: "На сайте опубликовано актуальное объявление о pet sitting в Нови-Саде. Стоимость размещения, обязательные поля и правила внешних ссылок по проверенным страницам не установлены; отдельные объявления считайте непроверенными предложениями.", sr: "Na sajtu postoji javni oglas za pet sitting u Novom Sadu. Cena postavljanja, obavezna polja i pravila za spoljne linkove nisu utvrđeni; pojedinačne oglase tretirajte kao neproverene ponude." },
    href: "https://poisk.rs/offers/2119-pet_sitting_in_novi_sad_tatyana.html",
  },
  {
    name: "Halo Oglasi",
    copy: { en: "Classified listings include local pet-care categories. The current price page lists a standard Usluge-category ad at 600 RSD for 30 days; promoted placements cost more. External-link permission and service-specific fields need checking in the submission flow.", ru: "В объявлениях есть местные категории ухода за животными. Текущий прайс указывает стандартное объявление в категории Usluge за 600 RSD на 30 дней; выделенное размещение стоит дороже. Правила внешней ссылки и поля для услуги нужно проверить в форме.", sr: "Oglasnik ima lokalne kategorije za brigu o ljubimcima. Važeći cenovnik navodi standardni oglas u kategoriji Usluge za 600 RSD na 30 dana; istaknuti oglasi su skuplji. Dozvolu za eksterni link i polja za uslugu proverite u formularu." },
    href: "https://www.halooglasi.com/oglasavanje",
  },
];
