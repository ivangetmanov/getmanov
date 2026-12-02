import { billableStayDays, calendarDayDifference } from "./pet-sitting-calendar.mjs";

export const petSittingBusiness = {
  telegramUsername: "ya_kushka",
  homeVisits: {
    standardVisitPrice: 1500,
    dogVisitWithWalkPrice: 2000,
    includedPetQuantity: { min: 1, max: 3 },
    dogWalkMinutes: 30,
    usualDurationMinutes: { min: 30, max: 60 },
    visitsPerDay: [1, 2, 3],
    minimumVisits: 1,
    oneOffVisitsAllowed: true,
    animals: ["cat", "dog", "cat_and_dog"],
    serviceArea: {
      geoJsonPath: "/data/home-visits-service-areas.geojson",
      extendedVisitSurcharge: 500,
      baseAreas: [
        { ru: "Петроварадин", en: "Petrovaradin", sr: "Petrovaradin", hu: "Petrovaradin", uk: "Петроварадин", de: "Petrovaradin" },
        { ru: "центр Нови-Сада", en: "central Novi Sad", sr: "centar Novog Sada", hu: "Novi Sad központja (Újvidék)", uk: "центр Нового Саду", de: "Zentrum von Novi Sad" },
        { ru: "Лиман", en: "Liman", sr: "Liman", hu: "Liman", uk: "Ліман", de: "Liman" },
        { ru: "Грбавица", en: "Grbavica", sr: "Grbavica", hu: "Grbavica", uk: "Ґрбавиця", de: "Grbavica" },
        { ru: "Мишелук и ближайшие удобные районы вдоль основного маршрута", en: "Mišeluk and nearby practical areas along the main route", sr: "Mišeluk i obližnji delovi uz glavnu rutu", hu: "Mišeluk és a fő útvonal mentén fekvő közeli részek", uk: "Мішелук та прилеглі райони вздовж основного маршруту", de: "Mišeluk und nahe gelegene Bereiche entlang der Hauptroute" },
      ],
      extendedAreas: [
        { ru: "Клиса и Найлон-пияца", en: "Klisa and Najlon pijaca", sr: "Klisa i Najlon pijaca", hu: "Klisa és a Najlon pijaca piac", uk: "Кліса та ринок Najlon pijaca", de: "Klisa und der Markt Najlon pijaca" },
        { ru: "более удалённые западные и юго-западные части Нови-Сада", en: "farther western and southwestern parts of Novi Sad", sr: "udaljeniji zapadni i jugozapadni delovi Novog Sada", hu: "Novi Sad távolabbi nyugati és délnyugati részei", uk: "віддаленіші західні та південно-західні райони Нового Саду", de: "weiter entfernte westliche und südwestliche Teile von Novi Sad" },
        { ru: "более удалённые части вокруг Сремской Каменицы", en: "farther parts around Sremska Kamenica", sr: "udaljeniji delovi oko Sremske Kamenice", hu: "Sremska Kamenica távolabbi részei", uk: "віддаленіші райони навколо Сремської Камениці", de: "weiter entfernte Bereiche um Sremska Kamenica" },
      ],
      copy: {
        ru: "В зелёной зоне действует базовая цена. В жёлтой к стоимости визита добавляется 500 RSD.",
        en: "The base price applies in the green area. In the yellow area, 500 RSD is added per visit.",
        sr: "U zelenoj zoni važi osnovna cena. U žutoj zoni se na cenu svake posete dodaje 500 RSD.",
        hu: "A zöld zónában az alapár érvényes. A sárga zónában látogatásonként 500 RSD felárat számítunk fel.",
        uk: "У зеленій зоні діє базова ціна. У жовтій зоні до вартості кожного візиту додається 500 RSD.",
        de: "In der grünen Zone gilt der Grundpreis. In der gelben Zone kommen pro Besuch 500 RSD hinzu.",
      },
      noteCopy: {
        ru: "Если не уверены, к какой зоне относится ваш адрес, отметьте примерное место на карте — стоимость покажем сразу.",
        en: "If you are not sure which area your address is in, mark the approximate location on the map and the price will update straight away.",
        sr: "Ako niste sigurni kojoj zoni pripada vaša adresa, označite približnu lokaciju na mapi i cena će se odmah prikazati.",
        hu: "Ha nem biztos benne, melyik zónába tartozik a címe, jelölje meg a hozzávetőleges helyet a térképen; az ár azonnal frissül.",
        uk: "Якщо не знаєте, до якої зони належить ваша адреса, позначте приблизне місце на карті — вартість одразу оновиться.",
        de: "Wenn Sie nicht sicher sind, zu welcher Zone Ihre Adresse gehört, markieren Sie den ungefähren Standort auf der Karte. Der Preis wird sofort aktualisiert.",
      },
      legend: {
        extended: { ru: "Расширенная зона · +500 RSD за визит", en: "Extended area · +500 RSD per visit", sr: "Šira zona · +500 RSD po poseti", hu: "Bővített zóna · +500 RSD látogatásonként", uk: "Розширена зона · +500 RSD за візит", de: "Erweiterte Zone · +500 RSD pro Besuch" },
        other: { ru: "За пределами обычной зоны", en: "Outside the usual service area", sr: "Van uobičajene zone", hu: "A szokásos szolgáltatási területen kívül", uk: "За межами звичайної зони", de: "Außerhalb des regulären Gebiets" },
        base: { ru: "Базовая зона · 1 500 RSD", en: "Base area · 1,500 RSD", sr: "Osnovna zona · 1.500 RSD", hu: "Alapzóna · 1 500 RSD", uk: "Базова зона · 1 500 RSD", de: "Grundzone · 1.500 RSD" },
      },
      popup: {
        base: { ru: "Базовая зона\n1 500 RSD за стандартный визит", en: "Base area\n1,500 RSD per standard visit", sr: "Osnovna zona\n1.500 RSD po standardnoj poseti", hu: "Alapzóna\n1 500 RSD egy szokásos látogatásért", uk: "Базова зона\n1 500 RSD за стандартний візит", de: "Grundzone\n1.500 RSD pro Standardbesuch" },
        extended: { ru: "Расширенная зона\n+500 RSD за визит", en: "Extended area\n+500 RSD per visit", sr: "Šira zona\n+500 RSD po poseti", hu: "Bővített zóna\n+500 RSD látogatásonként", uk: "Розширена зона\n+500 RSD за візит", de: "Erweiterte Zone\n+500 RSD pro Besuch" },
      },
    },
    introductoryMeeting: { optional: true, free: true, usuallyHandledBy: "Anna" },
    dogWalk: { optional: true, standaloneAllowed: false },
    medication: { accordingToOwnerInstructions: true, complexCareByAgreement: true, injectionsPromised: false },
    reporting: { afterEveryVisit: true, photos: 2, videos: 2, writtenUpdate: true },
    reportingCopy: {
      ru: "После каждого визита присылаем фото и видео и подробно рассказываем, как питомец себя чувствует и что мы сделали.",
      en: "After every visit, we send photos and videos and tell you how your pet is doing and what we did.",
      sr: "Posle svake posete šaljemo fotografije i video i javljamo kako je ljubimac i šta smo uradili.",
      hu: "Minden látogatás után fényképeket és videókat küldünk, és elmondjuk, hogy van a kedvence, illetve mit végeztünk el.",
      uk: "Після кожного візиту надсилаємо фото й відео та розповідаємо, як почувається ваш улюбленець і що ми зробили.",
      de: "Nach jedem Besuch senden wir Fotos und Videos und berichten, wie es Ihrem Tier geht und was wir gemacht haben.",
    },
    smallHomeTasksByAgreement: ["water_a_few_plants", "feed_fish", "briefly_air_apartment", "basic_home_check"],
    payment: { method: "cash", timing: "in_advance", cancellationsAfterPaymentRefundable: false },
    paymentCopy: {
      ru: "Визиты оплачиваются наличными заранее, до начала услуги.",
      en: "Visits are paid for in cash before the service begins.",
      sr: "Posete se plaćaju unapred, u gotovini, pre početka usluge.",
      hu: "A látogatások díját készpénzben, a szolgáltatás megkezdése előtt kell kifizetni.",
      uk: "Візити оплачуються готівкою наперед, до початку послуги.",
      de: "Die Besuche werden vor Beginn der Betreuung bar bezahlt.",
    },
    accessCopy: {
      ru: "Ключи и доступ передаём так, как удобно вам и нам — обычно договариваемся об этом заранее.",
      en: "We arrange keys and access in whatever way works for both you and us, usually agreeing the details in advance.",
      sr: "O predaji ključeva i pristupu dogovaramo se unapred, na način koji odgovara svima.",
      hu: "A kulcsok átadását és a bejutást előre egyeztetjük, mindkét fél számára megfelelő módon.",
      uk: "Ключі та доступ передаємо у зручний для всіх спосіб, зазвичай домовляємося про це заздалегідь.",
      de: "Die Schlüsselübergabe und der Zugang werden im Voraus so vereinbart, wie es für beide Seiten passt.",
    },
    whoVisitsCopy: {
      ru: "Приезжает кто-то из нас — Аня или Ваня, а иногда можем приехать вдвоём. Если для вас важно, чтобы приходил кто-то конкретный, просто скажите об этом заранее.",
      en: "One of us — Anna or Ivan — will visit, and sometimes we may come together. If you prefer a specific person, just tell us in advance.",
      sr: "U posetu dolazi Ana ili Ivan, u zavisnosti od obaveza, a ponekad možemo doći zajedno. Ako vam je važno ko će doći, samo nam recite unapred.",
      hu: "Anna vagy Ivan megy a látogatásra, a teendőinktől függően; néha együtt is érkezhetünk. Ha fontos, hogy melyikünk jöjjön, kérjük, jelezze előre.",
      uk: "На візит приїде Анна або Іван, залежно від наших справ; іноді ми можемо приїхати разом. Якщо для вас важливо, хто саме прийде, скажіть нам заздалегідь.",
      de: "Anna oder Ivan kommt vorbei, je nach unseren Terminen manchmal auch gemeinsam. Wenn Ihnen wichtig ist, wer kommt, sagen Sie uns bitte vorher Bescheid.",
    },
  },
  longStayFromDays: 14,
  pricing: {
    1: { shortStayMaxDays: 3, shortStayDailyRate: 2000, standardDailyRate: 1500 },
    2: { shortStayMaxDays: 3, shortStayDailyRate: 3000, standardDailyRate: 2500 },
  },
  pagePaths: {
    ru: {
      main: "/ru/novi-sad/pet-sitting/",
      dogs: "/ru/novi-sad/pet-sitting/dogs/",
      cats: "/ru/novi-sad/pet-sitting/cats/",
      homeVisits: "/ru/novi-sad/pet-sitting/home-visits/",
    },
    en: {
      main: "/en/novi-sad/pet-sitting/",
      dogs: "/en/novi-sad/pet-sitting/dogs/",
      cats: "/en/novi-sad/pet-sitting/cats/",
      homeVisits: "/en/novi-sad/pet-sitting/home-visits/",
    },
    sr: {
      main: "/sr/novi-sad/pet-sitting/",
      dogs: "/sr/novi-sad/pet-sitting/dogs/",
      cats: "/sr/novi-sad/pet-sitting/cats/",
      homeVisits: "/sr/novi-sad/pet-sitting/home-visits/",
    },
    hu: {
      main: "/hu/novi-sad/pet-sitting/",
      dogs: "/hu/novi-sad/pet-sitting/dogs/",
      cats: "/hu/novi-sad/pet-sitting/cats/",
      homeVisits: "/hu/novi-sad/pet-sitting/home-visits/",
    },
    uk: {
      main: "/uk/novi-sad/pet-sitting/",
      dogs: "/uk/novi-sad/pet-sitting/dogs/",
      cats: "/uk/novi-sad/pet-sitting/cats/",
      homeVisits: "/uk/novi-sad/pet-sitting/home-visits/",
    },
    de: {
      main: "/de/novi-sad/pet-sitting/",
      dogs: "/de/novi-sad/pet-sitting/dogs/",
      cats: "/de/novi-sad/pet-sitting/cats/",
      homeVisits: "/de/novi-sad/pet-sitting/home-visits/",
    },
  },
  pageLabels: {
    ru: { main: "Домашняя передержка", dogs: "Передержка собак", cats: "Передержка кошек", homeVisits: "Выезды к питомцу домой" },
    en: { main: "Pet boarding", dogs: "Dog boarding", cats: "Cat boarding", homeVisits: "In-home pet sitting" },
    sr: { main: "Čuvanje ljubimaca kod nas", dogs: "Čuvanje pasa", cats: "Čuvanje mačaka", homeVisits: "Obilasci ljubimaca kod kuće" },
    hu: { main: "Kisállat-felügyelet otthonunkban", dogs: "Kutyafelügyelet", cats: "Macskafelügyelet", homeVisits: "Kisállat-felügyelet otthonában" },
    uk: { main: "Перетримка тварин у нас удома", dogs: "Перетримка собак", cats: "Перетримка котів", homeVisits: "Догляд за тваринами вдома" },
    de: { main: "Haustierbetreuung bei uns zu Hause", dogs: "Hundebetreuung", cats: "Katzenbetreuung", homeVisits: "Betreuung zu Hause" },
  },
  articlePaths: {
    ru: {
      main: ["/ru/novi-sad/pet-sitting/pet-sitter-vs-boarding/"],
      dogs: ["/ru/novi-sad/pet-sitting/prepare-dog-for-boarding/"],
      cats: [
        "/ru/novi-sad/pet-sitting/can-cat-stay-alone-for-a-week/",
        "/ru/novi-sad/pet-sitting/prepare-cat-for-boarding/",
      ],
    },
    en: {
      main: ["/en/novi-sad/pet-sitting/pet-sitter-vs-boarding/"],
      dogs: ["/en/novi-sad/pet-sitting/prepare-dog-for-boarding/"],
      cats: [
        "/en/novi-sad/pet-sitting/can-cat-stay-alone-for-a-week/",
        "/en/novi-sad/pet-sitting/prepare-cat-for-boarding/",
      ],
    },
    sr: {
      main: ["/sr/novi-sad/pet-sitting/pet-sitter-vs-boarding/"],
      dogs: ["/sr/novi-sad/pet-sitting/prepare-dog-for-boarding/"],
      cats: [
        "/sr/novi-sad/pet-sitting/can-cat-stay-alone-for-a-week/",
        "/sr/novi-sad/pet-sitting/prepare-cat-for-boarding/",
      ],
    },
    hu: {
      main: ["/hu/novi-sad/pet-sitting/pet-sitter-vs-boarding/"],
      dogs: ["/hu/novi-sad/pet-sitting/prepare-dog-for-boarding/"],
      cats: ["/hu/novi-sad/pet-sitting/can-cat-stay-alone-for-a-week/", "/hu/novi-sad/pet-sitting/prepare-cat-for-boarding/"],
    },
    uk: {
      main: ["/uk/novi-sad/pet-sitting/pet-sitter-vs-boarding/"],
      dogs: ["/uk/novi-sad/pet-sitting/prepare-dog-for-boarding/"],
      cats: ["/uk/novi-sad/pet-sitting/can-cat-stay-alone-for-a-week/", "/uk/novi-sad/pet-sitting/prepare-cat-for-boarding/"],
    },
    de: {
      main: ["/de/novi-sad/pet-sitting/pet-sitter-vs-boarding/"],
      dogs: ["/de/novi-sad/pet-sitting/prepare-dog-for-boarding/"],
      cats: ["/de/novi-sad/pet-sitting/can-cat-stay-alone-for-a-week/", "/de/novi-sad/pet-sitting/prepare-cat-for-boarding/"],
    },
  },
};

export function isAllowedPetSittingSourcePage(locale, pageKind, sourcePage) {
  if (sourcePage === petSittingBusiness.pagePaths[locale]?.[pageKind]) return true;
  return petSittingBusiness.articlePaths[locale]?.[pageKind]?.includes(sourcePage) ?? false;
}

export function formatRsd(amount, locale = "ru") {
  const separator = locale === "en" ? "," : ["sr", "de"].includes(locale) ? "." : " ";
  return String(amount).replace(/\B(?=(\d{3})+(?!\d))/g, separator);
}

export function russianDayForm(days) {
  const count = Math.abs(Number(days));
  const lastDigit = count % 10;
  const lastTwoDigits = count % 100;

  if (lastDigit === 1 && lastTwoDigits !== 11) return "день";
  if ([2, 3, 4].includes(lastDigit) && ![12, 13, 14].includes(lastTwoDigits)) return "дня";
  return "дней";
}

export function formatRussianStayDuration(days) {
  return `${days} ${russianDayForm(days)} передержки`;
}

export function formatSerbianStayDuration(days) {
  const count = Math.abs(Number(days));
  const lastDigit = count % 10;
  const lastTwoDigits = count % 100;
  const unit = lastDigit === 1 && lastTwoDigits !== 11 ? "dan" : "dana";
  return `${days} ${unit} boravka`;
}

export function formatLocalizedStayDuration(days, locale) {
  if (locale === "ru") return formatRussianStayDuration(days);
  if (locale === "sr") return formatSerbianStayDuration(days);
  if (locale === "en") return `${days} ${Number(days) === 1 ? "day" : "days"} of stay`;
  if (locale === "hu") return `${days} nap felügyelet`;
  if (locale === "de") return `${days} ${Number(days) === 1 ? "Tag" : "Tage"} Betreuung`;
  if (locale === "uk") {
    const n = Math.abs(Number(days));
    const mod100 = n % 100;
    const word = mod100 >= 11 && mod100 <= 14 ? "діб" : n % 10 === 1 ? "доба" : [2, 3, 4].includes(n % 10) ? "доби" : "діб";
    return `${days} ${word} перетримки`;
  }
  return `${days} days`;
}

export function calculatePetSittingQuote(arrival, departure, quantity) {
  const petQuantity = Number(quantity);
  if (!arrival || !departure || ![1, 2].includes(petQuantity)) return null;

  let billableDays;
  try {
    billableDays = billableStayDays(arrival, departure);
  } catch {
    return null;
  }
  if (!billableDays) return null;

  if (billableDays >= petSittingBusiness.longStayFromDays) {
    return {
      billableDays,
      quantity: petQuantity,
      dailyRate: null,
      total: null,
      individualPricing: true,
    };
  }

  const pricing = petSittingBusiness.pricing[petQuantity];
  const dailyRate = billableDays <= pricing.shortStayMaxDays
    ? pricing.shortStayDailyRate
    : pricing.standardDailyRate;

  return {
    billableDays,
    quantity: petQuantity,
    dailyRate,
    total: billableDays * dailyRate,
    individualPricing: false,
  };
}

export function calculateHomeVisitQuote(dateFrom, dateTo, visitsPerDay, dogWalk, serviceZone) {
  const rules = petSittingBusiness.homeVisits;
  const dailyVisits = Number(visitsPerDay);
  let dayDifference;
  try {
    dayDifference = calendarDayDifference(dateFrom, dateTo);
  } catch {
    return null;
  }
  if (dayDifference < 0 || !rules.visitsPerDay.includes(dailyVisits) || !["green", "yellow", "outside"].includes(serviceZone)) return null;

  const days = dayDifference + 1;
  const visitCount = days * dailyVisits;
  const basePerVisit = dogWalk ? rules.dogVisitWithWalkPrice : rules.standardVisitPrice;
  const surcharge = serviceZone === "yellow" ? rules.serviceArea.extendedVisitSurcharge : 0;
  const perVisit = basePerVisit + surcharge;
  const needsConfirmation = serviceZone === "outside";
  return {
    days,
    visitCount,
    basePerVisit,
    surcharge,
    perVisit,
    total: needsConfirmation ? null : visitCount * perVisit,
    needsConfirmation,
    confirmationReason: needsConfirmation ? "outside_service_area" : null,
  };
}
