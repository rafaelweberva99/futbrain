/**
 * Importa el historial personal de un hincha (los partidos a los que fue) desde una planilla.
 *
 * Formato de planilla que se espera (el de davooxeneize, «HISTORIAL MIO EN CANCHA»): una fila por
 * partido, con estas columnas (se aceptan variantes de nombre, con o sin tilde):
 *
 *   Año | Local | Resultado | Visitante | Competencia | Ronda
 *   2018 | Boca | 2-2 | River Plate | Libertadores | Final
 *
 * La planilla no trae la fecha, así que cada fila se busca en la base entre los partidos del club ese
 * año calendario con el mismo resultado; el rival se reconoce por el nombre (abreviaturas incluidas:
 * «Atl. Tucumán», «Dep. Tolima», «Argentinos Jrs.», «Estudiantes LP», «DIM») y la competencia solo
 * desempata. Local y visitante pueden venir invertidos (finales en cancha neutral).
 * Las columnas extra (colores, goleadores, totales) se ignoran.
 */

export interface HistorialRow {
  line: number;
  year: number;
  home: string;
  away: string;
  homeGoals: number;
  awayGoals: number;
  competition: string;
  round: string;
}

export interface CandidateMatch {
  id: string;
  date: string;
  homeId: string;
  awayId: string;
  homeGoals: number;
  awayGoals: number;
  competitionId: string;
  stage: string | null;
}

export type TeamNames = (teamId: string) => string[];

export type MatchResult =
  | { status: "ok"; row: HistorialRow; match: CandidateMatch; note?: string }
  | { status: "ambiguous"; row: HistorialRow; matches: CandidateMatch[] }
  | { status: "not-found"; row: HistorialRow; reason: string }
  | { status: "skipped"; row: HistorialRow; reason: string };

const COLUMNS: Record<keyof Omit<HistorialRow, "line" | "homeGoals" | "awayGoals"> | "result", string[]> = {
  year: ["ano", "year", "temporada"],
  home: ["local"],
  result: ["resultado", "marcador"],
  away: ["visitante", "visita"],
  competition: ["competencia", "competicion", "torneo"],
  round: ["ronda", "fase", "instancia", "etapa"],
};

function plain(s: string): string {
  return s
    .normalize("NFD")
    .replace(/[̀-ͯ]/g, "")
    .toLowerCase()
    .trim();
}

/** Lee las filas de la planilla (ya parseada como CSV). Ignora filas vacías y de totales. */
export function readHistorial(records: Record<string, string>[]): { rows: HistorialRow[]; errors: string[] } {
  const rows: HistorialRow[] = [];
  const errors: string[] = [];
  if (!records.length) return { rows, errors: ["La planilla está vacía."] };
  const headers = Object.keys(records[0]);
  const col = {} as Record<keyof typeof COLUMNS, string>;
  for (const [key, names] of Object.entries(COLUMNS) as [keyof typeof COLUMNS, string[]][]) {
    const found = headers.find((h) => names.includes(plain(h).replace(/ñ/g, "n")));
    if (!found && key !== "competition" && key !== "round") {
      return { rows, errors: [`Falta la columna «${names[0]}» (columnas encontradas: ${headers.join(", ")}).`] };
    }
    col[key] = found ?? "";
  }
  records.forEach((r, i) => {
    const line = i + 2;
    const yearText = r[col.year] ?? "";
    if (!yearText && !r[col.home] && !r[col.away]) return;
    const year = Number(yearText.match(/\d{4}/)?.[0]);
    const score = (r[col.result] ?? "").match(/^\s*(\d+)\s*[-–:]\s*(\d+)/);
    if (!year || !score || !r[col.home] || !r[col.away]) {
      errors.push(`Fila ${line}: falta el año, los equipos o el resultado («${Object.values(r).join(" | ")}»).`);
      return;
    }
    rows.push({
      line,
      year,
      home: r[col.home],
      away: r[col.away],
      homeGoals: Number(score[1]),
      awayGoals: Number(score[2]),
      competition: col.competition ? (r[col.competition] ?? "") : "",
      round: col.round ? (r[col.round] ?? "") : "",
    });
  });
  return { rows, errors };
}

const STOP = new Set(["de", "del", "la", "el", "los", "y", "club", "fc", "ca"]);
const ALIASES: Record<string, string> = {
  dim: "independiente medellin",
  atl: "atletico",
  dep: "deportivo",
  jrs: "juniors",
  jr: "juniors",
  gral: "general",
  sp: "sportivo",
  ind: "independiente",
  u: "universidad",
  lp: "la plata",
  ldu: "liga de quito",
};

function tokens(name: string, expand: boolean): string[] {
  const words = plain(name)
    .replace(/\(.*?\)/g, " ")
    .replace(/['’`]/g, "")
    .replace(/[^a-z0-9]+/g, " ")
    .split(" ")
    .filter(Boolean);
  const out = expand ? words.flatMap((w) => (ALIASES[w] ?? w).split(" ")) : words;
  return out.filter((w) => !STOP.has(w));
}

/**
 * Parecido entre un nombre de la planilla y los nombres de un equipo de la base: la fracción de palabras
 * de la planilla que empiezan alguna palabra del equipo («Atl.» → «Atlético», «Jrs.» → «Juniors»).
 */
export function nameScore(written: string, teamNames: string[]): number {
  const want = tokens(written, true);
  if (!want.length) return 0;
  let best = 0;
  for (const n of teamNames) {
    const have = tokens(n, false);
    const hits = want.filter((w) => have.some((h) => h.startsWith(w) || (w.length >= 6 && w.startsWith(h) && h.length >= 5)));
    // «Atl. Paranaense» frente a «Athletico Paranaense»: basta la palabra larga y distintiva.
    const strong = hits.some((w) => w.length >= 5);
    const score = hits.length / want.length;
    if (strong || score === 1) best = Math.max(best, score);
  }
  return best;
}

const COMPETITION_HINTS: [RegExp, string[]][] = [
  [/libertadores/, ["copa-libertadores"]],
  [/sudamericana/, ["copa-sudamericana"]],
  [/recopa/, ["recopa-sudamericana"]],
  [/copa argentina/, ["copa-argentina"]],
  [/copa (de la )?(super)?liga|copa lpf|copa diego/, ["copa-de-la-liga"]],
  [/supercopa/, ["supercopa-argentina", "supercopa-internacional", "supercopa-libertadores"]],
  [/trofeo de campeones/, ["trofeo-de-campeones"]],
  [/mundial|intercontinental/, ["mundial-de-clubes", "copa-intercontinental"]],
  [/nacional b|primera nacional|b nacional/, ["primera-nacional"]],
  [/superliga|socios|liga profesional|primera|torneo|apertura|clausura|inicial|transicion|campeonato/, ["primera-division"]],
];

function competitionIds(written: string): string[] | null {
  const p = plain(written);
  for (const [re, ids] of COMPETITION_HINTS) if (re.test(p)) return ids;
  return null;
}

/**
 * Busca una fila de la planilla entre los partidos del club. `candidates(year)` devuelve los partidos del
 * club en ese año calendario (con resultado).
 */
export function matchHistorialRow(
  row: HistorialRow,
  clubId: string,
  candidates: (year: number) => CandidateMatch[],
  names: TeamNames,
): MatchResult {
  if (/amistos/.test(plain(row.competition))) {
    return { status: "skipped", row, reason: "amistoso: la base no tiene amistosos" };
  }
  const clubNames = names(clubId);
  const homeIsClub = nameScore(row.home, clubNames);
  const awayIsClub = nameScore(row.away, clubNames);
  if (Math.max(homeIsClub, awayIsClub) < 0.5) {
    return { status: "not-found", row, reason: `ninguno de los dos equipos parece ser ${clubNames[0]}` };
  }
  const clubHome = homeIsClub >= awayIsClub;
  const rival = clubHome ? row.away : row.home;
  const clubGoals = clubHome ? row.homeGoals : row.awayGoals;
  const rivalGoals = clubHome ? row.awayGoals : row.homeGoals;

  const goalsFor = (m: CandidateMatch) => (m.homeId === clubId ? [m.homeGoals, m.awayGoals] : [m.awayGoals, m.homeGoals]);
  const rivalOf = (m: CandidateMatch) => (m.homeId === clubId ? m.awayId : m.homeId);

  for (const [year, note] of [
    [row.year, undefined],
    [row.year - 1, "la base lo tiene un año antes"],
    [row.year + 1, "la base lo tiene un año después"],
  ] as const) {
    const sameRival = candidates(year)
      .map((m) => ({ m, score: nameScore(rival, names(rivalOf(m))) }))
      .filter((x) => x.score >= 0.5);
    if (!sameRival.length) continue;
    const best = Math.max(...sameRival.map((x) => x.score));
    const byRival = sameRival.filter((x) => x.score === best).map((x) => x.m);
    let hits = byRival.filter((m) => {
      const [f, a] = goalsFor(m);
      return f === clubGoals && a === rivalGoals;
    });
    if (hits.length > 1) {
      const ids = competitionIds(row.competition);
      const narrowed = ids ? hits.filter((m) => ids.includes(m.competitionId)) : [];
      if (narrowed.length) hits = narrowed;
    }
    if (hits.length > 1) {
      // Ida y vuelta con el mismo resultado: decide quién fue local según la planilla.
      const sameVenue = hits.filter((m) => (m.homeId === clubId) === clubHome);
      if (sameVenue.length) hits = sameVenue;
    }
    if (hits.length === 1) {
      const m = hits[0];
      const swapped = (m.homeId === clubId) !== clubHome;
      const notes = [note, swapped ? "local y visitante invertidos en la planilla" : undefined].filter(Boolean);
      return { status: "ok", row, match: m, note: notes.length ? notes.join("; ") : undefined };
    }
    if (hits.length > 1) return { status: "ambiguous", row, matches: hits };
    if (year === row.year) {
      const seen = byRival.map((m) => `${m.date} ${goalsFor(m).join("-")}`).join(", ");
      return { status: "not-found", row, reason: `ese año la base tiene a ese rival con otro resultado: ${seen}` };
    }
  }
  return { status: "not-found", row, reason: `no hay partidos ante «${rival}» en ${row.year} (ni un año antes o después)` };
}
