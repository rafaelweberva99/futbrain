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

/**
 * Los goleadores del club que el hincha vio en la cancha, como la tabla de la planilla de davo:
 * cuántos goles de cada jugador, con los goles en contra a favor juntos en «En contra».
 * `goals` tiene los goles de los partidos vistos que tienen detalle. Un 0-0 cuenta como partido con detalle.
 */
export function scorersSeen(
  goals: Map<string, Goal[]>,
  matches: Pick<Match, "id" | "homeGoals" | "awayGoals">[],
  clubId: string,
): ScorersSummary {
  const table = new Map<string, ScorerSeen>();
  let withData = 0;
  for (const m of matches) {
    const gs = goals.get(m.id) ?? (m.homeGoals === 0 && m.awayGoals === 0 ? [] : undefined);
    if (!gs) continue;
    withData++;
    for (const g of gs) {
      if (g.teamId !== clubId) continue;
      const name = g.kind === "en contra" ? "En contra" : g.player;
      const row = table.get(name) ?? { player: name, goals: 0, penalties: 0 };
      row.goals++;
      if (g.kind === "penal") row.penalties++;
      table.set(name, row);
    }
  }
  const scorers = [...table.values()].sort(
    (a, b) => b.goals - a.goals || (a.player === "En contra" ? 1 : b.player === "En contra" ? -1 : a.player.localeCompare(b.player, "es")),
  );
  return { scorers, withData, total: matches.length };
}

/** «Tevez 34', Salvio 77' (p)»: los goles de un equipo en un partido, para mostrar bajo el resultado. */
export function goalLine(goals: Goal[], teamId: string): string {
  return byMinute(goals.filter((g) => g.teamId === teamId))
    .map((g) => {
      const surname = g.player.split(" ").slice(-1)[0];
      const note = g.kind === "penal" ? " (p)" : g.kind === "en contra" ? " (e/c)" : "";
      return `${g.kind === "en contra" ? g.player : surname}${g.minute ? ` ${g.minute}'` : ""}${note}`;
    })
    .join(", ");
}
