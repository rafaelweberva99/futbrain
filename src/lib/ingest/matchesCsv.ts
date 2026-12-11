/**
 * Formato CSV canónico de partidos (<DATA_DIR>/matches/*.csv), pensado para fuentes tabulares
 * como un Excel exportado. Una fila = un partido. Columnas (ver data/ar/README.md):
 *
 *   date          obligatoria  yyyy-mm-dd (hora local)
 *   competition   obligatoria  id de <DATA_DIR>/catalog/competitions.json
 *   home, away    obligatorias nombre del club tal como viene en la fuente (se resuelve con los alias)
 *   season        opcional     entero; por defecto el año de `date`
 *   tournament    opcional     'Apertura', 'Clausura', 'Copa de la Liga 2024', ...
 *   stage         opcional     'Fecha 12', 'Cuartos de final', 'Final', ...
 *   home_goals, away_goals     opcionales, ambos o ninguno (vacío = sin resultado; la fila se omite)
 *   home_pens, away_pens       opcionales, ambos o ninguno, solo si hubo empate (o en una
 *                              vuelta de ida y vuelta: stage con '(vuelta)', empate en el global)
 *   home_country, away_country opcionales, código de 3 letras (p.ej. BRA) para rivales extranjeros
 *   is_final      opcional     1/0, si/no, true/false (por defecto 0)
 *   source_ref    opcional     referencia a la fila/hoja original
 */

export interface CsvMatch {
  date: string;
  season: number;
  competition: string;
  tournament: string | null;
  stage: string | null;
  home: string;
  away: string;
  homeCountry: string | null;
  awayCountry: string | null;
  homeGoals: number;
  awayGoals: number;
  homePens: number | null;
  awayPens: number | null;
  isFinal: boolean;
  sourceRef: string | null;
}

export interface CsvParseResult {
  matches: CsvMatch[];
  /** Filas sin resultado (partidos no jugados o sin dato). */
  skipped: number;
  /** Errores por fila: la fila no se carga. */
  errors: string[];
}

export const REQUIRED_COLUMNS = ["date", "competition", "home", "away"] as const;
export const OPTIONAL_COLUMNS = [
  "season",
  "tournament",
  "stage",
  "home_goals",
  "away_goals",
  "home_pens",
  "away_pens",
  "home_country",
  "away_country",
  "is_final",
  "source_ref",
] as const;

const TRUE = new Set(["1", "si", "sí", "s", "true", "x", "yes"]);
const FALSE = new Set(["", "0", "no", "n", "false"]);

function int(v: string | undefined): number | null | "invalid" {
  const s = (v ?? "").trim();
  if (s === "") return null;
  return /^\d+$/.test(s) ? Number(s) : "invalid";
}

function isIsoDate(s: string): boolean {
  if (!/^\d{4}-\d{2}-\d{2}$/.test(s)) return false;
  const d = new Date(`${s}T00:00:00Z`);
  return !Number.isNaN(d.getTime()) && d.toISOString().slice(0, 10) === s;
}

/**
 * Valida filas ya parseadas (ver parseCsv). `competitions` es el conjunto de ids válidos.
 * `rowOffset` permite reportar números de línea del archivo (cabecera = línea 1).
 */
export function readCsvMatches(
  rows: Record<string, string>[],
  competitions: ReadonlySet<string>,
  rowOffset = 2,
): CsvParseResult {
  const out: CsvParseResult = { matches: [], skipped: 0, errors: [] };
  if (rows.length) {
    const missing = REQUIRED_COLUMNS.filter((c) => !(c in rows[0]));
    if (missing.length) {
      out.errors.push(`faltan columnas obligatorias: ${missing.join(", ")}`);
      return out;
    }
  }

  rows.forEach((r, i) => {
    const line = `línea ${i + rowOffset}`;
    const err = (msg: string) => out.errors.push(`${line}: ${msg}`);
    const date = (r.date ?? "").trim();
    const home = (r.home ?? "").trim();
    const away = (r.away ?? "").trim();
    const competition = (r.competition ?? "").trim();

    if (!isIsoDate(date)) return err(`fecha inválida "${r.date}" (se espera yyyy-mm-dd)`);
    if (!home || !away) return err("falta local o visita");
    if (home === away) return err(`local y visita son el mismo club ("${home}")`);
    if (!competitions.has(competition)) return err(`competición desconocida "${competition}"`);

    const hg = int(r.home_goals);
    const ag = int(r.away_goals);
    const hp = int(r.home_pens);
    const ap = int(r.away_pens);
    if ([hg, ag, hp, ap].includes("invalid")) return err("goles o penales no son enteros ≥ 0");
    if ((hg === null) !== (ag === null)) return err("hay goles de un solo equipo");
    if ((hp === null) !== (ap === null)) return err("hay penales de un solo equipo");
    if (hg === null) {
      if (hp !== null) return err("hay penales pero no goles");
      out.skipped++;
      return;
    }
    const secondLeg = /\(vuelta\)/i.test(r.stage ?? "");
    if (hp !== null && hg !== ag && !secondLeg) return err(`penales con resultado no empatado (${hg}-${ag})`);
    if (hp !== null && hp === ap) return err(`penales empatados (${hp}-${ap})`);

    const seasonRaw = int(r.season);
    if (seasonRaw === "invalid") return err(`temporada inválida "${r.season}"`);

    const finalRaw = (r.is_final ?? "").trim().toLowerCase();
    if (!TRUE.has(finalRaw) && !FALSE.has(finalRaw)) return err(`is_final inválido "${r.is_final}"`);

    const country = (v: string | undefined) => {
      const s = (v ?? "").trim().toUpperCase();
      return s || null;
    };
    const opt = (v: string | undefined) => (v ?? "").trim() || null;

    out.matches.push({
      date,
      season: seasonRaw ?? Number(date.slice(0, 4)),
      competition,
      tournament: opt(r.tournament),
      stage: opt(r.stage),
      home,
      away,
      homeCountry: country(r.home_country),
      awayCountry: country(r.away_country),
      homeGoals: hg as number,
      awayGoals: ag as number,
      homePens: hp as number | null,
      awayPens: ap as number | null,
      isFinal: TRUE.has(finalRaw),
      sourceRef: opt(r.source_ref),
    });
  });
  return out;
}
