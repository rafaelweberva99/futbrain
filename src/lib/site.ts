/**
 * Textos que dependen del país de la instalación. Chile es la opción por defecto; la versión argentina
 * se activa con `SITE_COUNTRY=ar` o, si esa variable no está, con `DATA_DIR=data/ar`.
 */
export type SiteCountry = "cl" | "ar";

export type Source = {
  name: string;
  url: string;
  /** Qué aporta y quiénes son sus autores. */
  detail: string;
};

export type SiteConfig = {
  country: SiteCountry;
  locale: string;
  description: string;
  /** «del fútbol chileno», para la portada. */
  footballOf: string;
  clubsLabel: string;
  federation: string;
  sources: Source[];
  license?: { name: string; url: string };
};

export function siteCountry(env: Record<string, string | undefined> = process.env): SiteCountry {
  const explicit = (env.SITE_COUNTRY ?? "").trim().toLowerCase();
  if (explicit === "ar" || explicit === "cl") return explicit;
  const dir = (env.DATA_DIR ?? "").replace(/[\\/]+$/, "");
  return /(^|[\\/])ar$/.test(dir) ? "ar" : "cl";
}

const CL: SiteConfig = {
  country: "cl",
  locale: "es-CL",
  description:
    "Tu carnet de hincha del fútbol chileno. Marca los partidos a los que fuiste al estadio y descubre si eres cábala o yeta.",
  footballOf: "del fútbol chileno",
  clubsLabel: "clubes chilenos",
  federation: "ANFP",
  sources: [
    {
      name: "worldfootball.net vía yorobot/cache.wfb.txt",
      url: "https://github.com/yorobot/cache.wfb.txt",
      detail: "Resultados históricos en formato Football.TXT.",
    },
  ],
};

const AR: SiteConfig = {
  country: "ar",
  locale: "es-AR",
  description:
    "Tu carnet de hincha del fútbol argentino. Marca los partidos a los que fuiste al estadio y descubre si eres cábala o yeta.",
  footballOf: "del fútbol argentino",
  clubsLabel: "clubes argentinos y rivales",
  federation: "AFA",
  sources: [
    {
      name: "rhinoah/futbol-argentino-data",
      url: "https://github.com/rhinoah/futbol-argentino-data",
      detail: "Primera División, Primera Nacional, Copa Argentina y Copa de la Liga (CC BY-SA 4.0).",
    },
    {
      name: "Wikipedia en español",
      url: "https://es.wikipedia.org/",
      detail:
        "Copas Libertadores, Sudamericana, Conmebol y Mercosur, finales, liguillas y copas especiales (autores en el historial de cada artículo; CC BY-SA 4.0).",
    },
    {
      name: "RSSSF",
      url: "https://www.rsssf.org/",
      detail:
        "B Nacional 1990-2007, Supercopa, Máster, Copa de Oro y liguillas: Pablo Ciullini, Javier Roimiser, Juan Pablo Andrés, Gurgen Mahari, Julio Bovi Diogo, Miguel Alvim Gonzalez, José Luis Pierrend, Erik Garin, Osvaldo Gorgazzi y colaboradores.",
    },
  ],
  license: { name: "CC BY-SA 4.0", url: "https://creativecommons.org/licenses/by-sa/4.0/deed.es" },
};

export function site(env: Record<string, string | undefined> = process.env): SiteConfig {
  return siteCountry(env) === "ar" ? AR : CL;
}
