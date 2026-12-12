import type { Db } from "../db/client.ts";
import type { Goal, GoalKind } from "../domain/goals.ts";

/** Goles de esos partidos, agrupados por partido. Los partidos sin detalle de goles no aparecen. */
export function goalsForMatches(db: Db, matchIds: string[]): Map<string, Goal[]> {
  const out = new Map<string, Goal[]>();
  if (!matchIds.length) return out;
  const stmt = db.prepare(
    `SELECT match_id, team_id, player, minute, kind FROM goals WHERE match_id IN (SELECT value FROM json_each(?))`,
  );
  for (const r of stmt.all(JSON.stringify(matchIds)) as Record<string, string | null>[]) {
    const id = r.match_id as string;
    const list = out.get(id) ?? [];
    list.push({ matchId: id, teamId: r.team_id as string, player: r.player as string, minute: r.minute, kind: r.kind as GoalKind });
    out.set(id, list);
  }
  return out;
}
