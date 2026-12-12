import type { Match } from "./types.ts";

export type GoalKind = "gol" | "penal" | "en contra";

export interface Goal {
  matchId: string;
  teamId: string;
  player: string;
  minute: string | null;
  kind: GoalKind;
}

export interface ScorerSeen {
  /** Jugador, o «En contra» para los goles en contra que favorecieron al club. */
  player: string;
  goals: number;
  penalties: number;
}

export interface ScorersSummary {
  scorers: ScorerSeen[];
  /** Partidos vistos que tienen el detalle de goles cargado, y total de partidos vistos. */
  withData: number;
  total: number;
}

const minuteValue = (m: string | null) => {
  if (!m) return 999;
  const [base, extra] = m.split("+").map(Number);
  return base + (extra || 0) / 100;
};

/** Ordena los goles de un partido por minuto. */
export function byMinute(goals: Goal[]): Goal[] {
  return [...goals].sort((a, b) => minuteValue(a.minute) - minuteValue(b.minute));
}

const nameTokens = (name: string) =>
  name.normalize("NFD").replace(/[\u0300-\u036f]/g, "").toLowerCase().split(/[\s.]+/).filter(Boolean);

/** ¿«short» es una forma abreviada de «full»? Sus partes aparecen en orden (una inicial vale por la palabra)
 *  y termina con el mismo apellido: «Palermo», «G. B.S.» o «Alfredo Moreno» frente a «Alfredo David Moreno». */
function abbreviates(short: string[], full: string[]): boolean {
  const words = (t: string[]) => t.filter((x) => x.length > 1).length;
  if (!short.length || words(full) <= words(short)) return false;
  const fits = (a: string, b: string) => (a.length === 1 ? b.startsWith(a) : a === b);
  if (!fits(short[short.length - 1], full[full.length - 1])) return false;
  let j = 0;
  for (const t of short.slice(0, -1)) {
    while (j < full.length - 1 && !fits(t, full[j])) j++;
    if (j >= full.length - 1) return false;
    j++;
  }
  return true;
}

/**
 * RSSSF suele escribir solo el apellido o iniciales («Palermo», «Guillermo B.S.») y Wikipedia el nombre completo
 * («Martín Palermo»). Un nombre se suma al más completo si es el único goleador del club que encaja con él.
 * Con dos posibles (dos González), quedan separados.
 */
function mergeShortNames(table: Map<string, ScorerSeen>): Map<string, ScorerSeen> {
  const rows = [...table.values()]
    .filter((r) => r.player !== "En contra")
    .sort((a, b) => nameTokens(a.player).length - nameTokens(b.player).length);
  for (const short of rows) {
    const a = nameTokens(short.player);
    const fulls = rows.filter((full) => full !== short && table.has(full.player) && abbreviates(a, nameTokens(full.player)));
    if (fulls.length !== 1) continue;
    fulls[0].goals += short.goals;
    fulls[0].penalties += short.penalties;
    table.delete(short.player);
  }
  return table;
}

/**
 * Los goleadores del club que el hincha vio en la cancha, como la tabla de la planilla de davo:
 * cuántos goles de cada jugador, con los goles en contra a favor juntos en «En contra».
 * Un partido tiene detalle si están todos los goles del club (tantos como su marcador); si el club no hizo
 * goles, no falta nada. Los goles del rival no hacen falta: muchas fuentes solo traen los de un equipo.
 */
export function scorersSeen(
  goals: Map<string, Goal[]>,
  matches: Pick<Match, "id" | "homeGoals" | "awayGoals" | "homeTeamId" | "awayTeamId">[],
  clubId: string,
): ScorersSummary {
  const table = new Map<string, ScorerSeen>();
  let withData = 0;
  for (const m of matches) {
    const clubGoals = m.homeTeamId === clubId ? m.homeGoals : m.awayTeamId === clubId ? m.awayGoals : null;
    if (clubGoals == null) continue;
    const own = (goals.get(m.id) ?? []).filter((g) => g.teamId === clubId);
    if (own.length !== clubGoals) continue;
    withData++;
    for (const g of own) {
      const name = g.kind === "en contra" ? "En contra" : g.player;
      const row = table.get(name) ?? { player: name, goals: 0, penalties: 0 };
      row.goals++;
      if (g.kind === "penal") row.penalties++;
      table.set(name, row);
    }
  }
  const scorers = [...mergeShortNames(table).values()].sort(
    (a, b) => b.goals - a.goals || (a.player === "En contra" ? 1 : b.player === "En contra" ? -1 : a.player.localeCompare(b.player, "es")),
  );
  return { scorers, withData, total: matches.length };
}

/** «Tevez 34', Salvio 77' (p)»: los goles de un equipo en un partido, para mostrar bajo el resultado. */
export function goalLine(goals: Goal[], teamId: string): string {
  return byMinute(goals.filter((g) => g.teamId === teamId))
    .map((g) => {
      const surname = g.player.replace(/^(\p{L}\.\s?)+/u, "").split(" ").slice(-1)[0] || g.player;
      const note = g.kind === "penal" ? " (p)" : g.kind === "en contra" ? " (e/c)" : "";
      return `${g.kind === "en contra" ? g.player : surname}${g.minute ? ` ${g.minute}'` : ""}${note}`;
    })
    .join(", ");
}
