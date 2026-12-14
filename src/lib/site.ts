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

import { MIN_MATCHES_FOR_VERDICT, type Verdict, type VerdictKey } from "./domain/stats.ts";

export type Feature = { title: string; text: string };

/** Textos visibles que cambian de país a país: Chile tutea («marca», «eres»), Argentina vosea («marcá», «sos»). */
export type Copy = {
  /** Pregunta de la portada y del título del sitio. */
  question: string;
  lead: (matches: string, footballOf: string, since: string) => string;
  features: Feature[];
  /** El lugar donde está el hincha: «la galería», «la cancha». */
  standLabel: string;
  attendOwn: string;
  attendInfiltrado: string;
  infiltradoDone: (n: number) => string;
  infiltradoEmpty: string;
  noFinals: string;
  markHeading: string;
  rankingsLead: string;
  bestLabel: string;
  worstLabel: string;
  registerHeading: string;
  registerLead: string;
  chooseClub: string;
  chooseClubPlaceholder: string;
  haveAccount: string;
  goLogin: string;
  noCarnet: string;
  goRegister: string;
  profileNote: string;
  /** Errores al marcar un partido. */
  onlyOwnClub: string;
  notPlayedYet: string;
  /** «Puedes» / «Podés» (cambiar la visibilidad del carnet). */
  canChange: string;
  verdicts: Record<VerdictKey, { label: string; description: string }>;
};

export type SiteConfig = {
  country: SiteCountry;
  /** Nombre del sitio y las iniciales del logo. */
  brand: string;
  brandMark: string;
  locale: string;
  description: string;
  /** «del fútbol chileno», para la portada. */
  footballOf: string;
  clubsLabel: string;
  federation: string;
  sources: Source[];
  license?: { name: string; url: string };
  copy: Copy;
};

const CL_COPY: Copy = {
  question: "¿Eres cábala o yeta?",
  lead: (n, of, since) =>
    `Marca los partidos de tu club a los que fuiste al estadio y descubre tu efectividad como hincha. Con datos reales de ${n} partidos ${of}${since}.`,
  features: [
    { title: "Mufómetro", text: "Tu efectividad (puntos ganados / en disputa) en los partidos que viste. Más de 60%: cábala. Menos de 40%: yeta." },
    { title: "Clásicos", text: "Superclásico, Clásico Universitario, Porteño, de Colonias… cómo le va a tu club en los clásicos que viste." },
    { title: "Finales", text: "Las finales a las que fuiste, con penales incluidos. ¿Viste dar la vuelta o llorar?" },
    { title: "Modo Infiltrado", text: "¿Fuiste escondido a la galería rival? También cuenta, y lo separamos aparte." },
    { title: "Impacto real", text: "Comparamos tu efectividad con la del club en esas mismas temporadas: ¿sumas o restas?" },
    { title: "Rankings por club", text: "Los hinchas que más fueron a la cancha, club por club, y las mayores cábalas." },
  ],
  standLabel: "partidos en la galería",
  attendOwn: "Fui a la galería de mi club",
  attendInfiltrado: "Fui escondido a la galería rival",
  infiltradoDone: (n) => `${n} ${n === 1 ? "partido" : "partidos"} escondido en la galería rival`,
  infiltradoEmpty: "¿Fuiste escondido a la galería rival? También cuenta.",
  noFinals: "Todavía no marcas ninguna final.",
  markHeading: "Marca los partidos a los que fuiste",
  rankingsLead: "Los hinchas que más fueron a la cancha, club por club, y las mayores cábalas y yetas.",
  bestLabel: "Mayores cábalas",
  worstLabel: "Mayores yetas",
  registerHeading: "Crea tu carnet de hincha",
  registerLead: "Elige tu club: solo podrás marcar partidos de ese equipo.",
  chooseClub: "Elige tu club.",
  chooseClubPlaceholder: "Elige tu club…",
  haveAccount: "¿Ya tienes cuenta?",
  goLogin: "Ingresa",
  noCarnet: "¿No tienes carnet?",
  goRegister: "Créalo",
  canChange: "Puedes",
  onlyOwnClub: "Solo puedes marcar partidos de tu club.",
  notPlayedYet: "No puedes marcar un partido que aún no se juega.",
  profileNote: "Si cambias de club, solo se contarán los partidos marcados que involucren a tu nuevo club.",
  verdicts: {
    "sin-datos": {
      label: "Sin veredicto",
      description: `Marca al menos ${MIN_MATCHES_FOR_VERDICT} partidos para saber si eres cábala o yeta.`,
    },
    "cabala-absoluta": { label: "Cábala absoluta", description: "Tu club casi no pierde cuando vas. Te deberían pagar la entrada." },
    cabala: { label: "Cábala", description: "Más de 60% de efectividad cuando estás en la galería." },
    neutral: { label: "Hincha neutro", description: "Entre 40% y 60%: ni suerte ni mala pata." },
    yeta: { label: "Yeta", description: "Menos de 40% de efectividad cuando vas. Ojo." },
    "yeta-total": { label: "Yeta total", description: "Menos de 25%. Hay hinchas que te pagarían para que no vayas." },
  },
};

/**
 * Versión argentina: voseo y vocabulario de cancha («mufa», «aguante», «la popular», «dar la vuelta»).
 * Otro enfoque: el aguante en las buenas y en las malas (el Ascenso cuenta igual que Primera) y el
 * Modo Infiltrado como respuesta a la prohibición del público visitante (Primera, desde 2013).
 */
const AR_COPY: Copy = {
  question: "¿Sos cábala o mufa?",
  lead: (n, of, since) =>
    `Marcá los partidos de tu club a los que fuiste a la cancha y descubrí si sos cábala o mufa. ${n} partidos ${of}${since}: Primera, el Ascenso, la Copa Argentina y las copas internacionales.`,
  features: [
    {
      title: "Mufómetro",
      text: "Tu efectividad (puntos ganados / en juego) en los partidos que fuiste, comparada con la del club esas temporadas. Más de 60%: cábala. Menos de 40%: mufa.",
    },
    {
      title: "En las buenas y en las malas",
      text: "La B también cuenta: Primera Nacional y B Nacional desde 1990. Si estuviste en el descenso y en la vuelta a Primera, queda en tu carnet.",
    },
    {
      title: "Clásicos",
      text: "Superclásico, Avellaneda, Rosarino, Platense, Santafesino, Cordobés y el de barrios: cómo le fue a tu club en los clásicos que viste.",
    },
    {
      title: "Finales y copas",
      text: "Finales, Libertadores, Sudamericana y Copa Argentina, con penales incluidos. ¿Viste dar la vuelta olímpica o te volviste llorando?",
    },
    {
      title: "Modo Infiltrado",
      text: "Desde 2013 no hay público visitante en Primera. ¿Te metiste igual, camuflado en la tribuna rival? Cuenta aparte.",
    },
    {
      title: "Ranking de aguante",
      text: "Los hinchas que más fueron a la cancha, club por club. Y las mayores cábalas, y los más mufas.",
    },
  ],
  standLabel: "partidos en la cancha",
  attendOwn: "Fui a la cancha, con la hinchada de mi club",
  attendInfiltrado: "Fui camuflado a la tribuna rival",
  infiltradoDone: (n) => `${n} ${n === 1 ? "partido" : "partidos"} camuflado en la tribuna rival`,
  infiltradoEmpty: "¿Te metiste camuflado en la tribuna rival? También cuenta.",
  noFinals: "Todavía no marcaste ninguna final.",
  markHeading: "Marcá los partidos a los que fuiste",
  rankingsLead: "Los hinchas con más aguante: los que más fueron a la cancha, club por club. Y las mayores cábalas, y los más mufas.",
  bestLabel: "Mayores cábalas",
  worstLabel: "Los más mufas",
  registerHeading: "Sacá tu carnet de hincha",
  registerLead: "Elegí tu club: solo vas a poder marcar partidos de ese equipo. Club hay uno solo.",
  chooseClub: "Elegí tu club.",
  chooseClubPlaceholder: "Elegí tu club…",
  haveAccount: "¿Ya tenés cuenta?",
  goLogin: "Ingresá",
  noCarnet: "¿No tenés carnet?",
  goRegister: "Sacalo",
  canChange: "Podés",
  onlyOwnClub: "Solo podés marcar partidos de tu club.",
  notPlayedYet: "No podés marcar un partido que todavía no se jugó.",
  profileNote: "De club no se cambia. Pero si igual lo hacés, solo se van a contar los partidos marcados de tu nuevo club.",
  verdicts: {
    "sin-datos": {
      label: "Sin veredicto",
      description: `Marcá al menos ${MIN_MATCHES_FOR_VERDICT} partidos para saber si sos cábala o mufa.`,
    },
    "cabala-absoluta": { label: "Cábala absoluta", description: "Tu club casi no pierde cuando vas. El club te tendría que pagar la entrada." },
    cabala: { label: "Cábala", description: "Más de 60% de efectividad cuando estás en la cancha." },
    neutral: { label: "Ni fu ni fa", description: "Entre 40% y 60%: ni cábala ni mufa." },
    yeta: { label: "Mufa", description: "Menos de 40% de efectividad cuando vas. Anulo mufa." },
    "yeta-total": { label: "Mufa total", description: "Menos de 25%. Hay hinchas que te pagarían para que no vayas." },
  },
};

export function siteCountry(env: Record<string, string | undefined> = process.env): SiteCountry {
  const explicit = (env.SITE_COUNTRY ?? "").trim().toLowerCase();
  if (explicit === "ar" || explicit === "cl") return explicit;
  const dir = (env.DATA_DIR ?? "").replace(/[\\/]+$/, "");
  return /(^|[\\/])ar$/.test(dir) ? "ar" : "cl";
}

const CL: SiteConfig = {
  country: "cl",
  brand: "GaleríaStats",
  brandMark: "GS",
  locale: "es-CL",
  description:
    "Tu carnet de hincha del fútbol chileno. Marca los partidos a los que fuiste al estadio y descubre si eres cábala o yeta.",
  footballOf: "del fútbol chileno",
  clubsLabel: "clubes chilenos",
  federation: "ANFP",
  copy: CL_COPY,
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
  brand: "TabloStats",
  brandMark: "TS",
  locale: "es-AR",
  description:
    "Tu carnet de hincha del fútbol argentino. Marcá los partidos a los que fuiste a la cancha y descubrí si sos cábala o mufa.",
  footballOf: "del fútbol argentino",
  clubsLabel: "clubes argentinos y rivales",
  federation: "AFA",
  copy: AR_COPY,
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
      name: "Wikipedia en inglés",
      url: "https://en.wikipedia.org/",
      detail:
        "Goleadores de los partidos con detalle, junto con los artículos de copas en español (autores en el historial de cada artículo; CC BY-SA 4.0).",
    },
    {
      name: "RSSSF",
      url: "https://www.rsssf.org/",
      detail:
        "B Nacional 1990-2007, Supercopa, Máster, Copa de Oro, liguillas y goleadores de Primera, B Nacional y copas: Pablo Ciullini, Javier Roimiser, Juan Pablo Andrés, Gurgen Mahari, Julio Bovi Diogo, Miguel Alvim Gonzalez, José Luis Pierrend, Erik Garin, Osvaldo Gorgazzi y colaboradores.",
    },
    {
      name: "Promiedos",
      url: "https://www.promiedos.com.ar/",
      detail:
        "Goleadores y minutos de los partidos de 2010 a 2026 (Primera, Primera Nacional, Copa Argentina, Copa de la Liga y copas). Fuente: Promiedos, cuyos términos permiten compartir su información citándola.",
    },
  ],
  license: { name: "CC BY-SA 4.0", url: "https://creativecommons.org/licenses/by-sa/4.0/deed.es" },
};

export function site(env: Record<string, string | undefined> = process.env): SiteConfig {
  return siteCountry(env) === "ar" ? AR : CL;
}

/** El veredicto del Mufómetro con los textos del país («Yeta» en Chile, «Mufa» en Argentina). */
export function localVerdict(v: Verdict, env: Record<string, string | undefined> = process.env): Verdict {
  return { key: v.key, ...site(env).copy.verdicts[v.key] };
}
