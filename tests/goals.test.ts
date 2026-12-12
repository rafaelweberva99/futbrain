import { describe, expect, it } from "vitest";
import { goalLine, scorersSeen, type Goal } from "../src/lib/domain/goals.ts";

const g = (matchId: string, teamId: string, player: string, minute: string | null, kind: Goal["kind"] = "gol"): Goal => ({
  matchId,
  teamId,
  player,
  minute,
  kind,
});

describe("goleadores que viste", () => {
  const goals = new Map<string, Goal[]>([
    ["m1", [g("m1", "boca", "Darío Benedetto", "12"), g("m1", "boca", "Darío Benedetto", "80", "penal"), g("m1", "river", "Rafael Borré", "6")]],
    ["m2", [g("m2", "boca", "Mauro Zárate", "65"), g("m2", "boca", "Luis Caicedo", "80", "en contra")]],
  ]);
  const m = (id: string, homeGoals: number, awayGoals: number, homeTeamId = "boca", awayTeamId = "river") => ({ id, homeGoals, awayGoals, homeTeamId, awayTeamId });
  const matches = [m("m1", 2, 1), m("m2", 2, 0), m("m3", 0, 0), m("m4", 1, 0), m("m5", 0, 3)];

  it("cuenta solo los goles del club, con los en contra aparte y al final", () => {
    const s = scorersSeen(goals, matches, "boca");
    expect(s.scorers).toEqual([
      { player: "Darío Benedetto", goals: 2, penalties: 1 },
      { player: "Mauro Zárate", goals: 1, penalties: 0 },
      { player: "En contra", goals: 1, penalties: 0 },
    ]);
  });

  it("tiene detalle si están todos los goles del club; sin goles del club no falta nada", () => {
    const s = scorersSeen(goals, matches, "boca");
    expect(s.withData).toBe(4); // m1, m2, m3 (0-0) y m5 (0-3); m4 tiene un gol de Boca sin cargar
    expect(s.total).toBe(5);
    // Para River: m1 completo (Borré), m2, m3 y m4 sin goles de River; a m5 le faltan sus 3 goles
    expect(scorersSeen(goals, matches, "river").withData).toBe(4);
  });

  it("arma la línea de goles por minuto", () => {
    expect(goalLine(goals.get("m1")!, "boca")).toBe("Benedetto 12', Benedetto 80' (p)");
    expect(goalLine(goals.get("m2")!, "boca")).toBe("Zárate 65', Luis Caicedo 80' (e/c)");
    expect(goalLine(goals.get("m1")!, "river")).toBe("Borré 6'");
  });

  it("suma el apellido solo (RSSSF) al nombre completo (Wikipedia) cuando no hay duda", () => {
    const mixed = new Map<string, Goal[]>([
      ["a", [g("a", "boca", "Martín Palermo", "10"), g("a", "boca", "Palermo", null), g("a", "boca", "G.Barros Schelotto", null)]],
      ["b", [g("b", "boca", "Guillermo Barros Schelotto", "5"), g("b", "boca", "González", null), g("b", "boca", "Guillermo B.S.", null)]],
      ["d", [g("d", "boca", "Alfredo Moreno", null), g("d", "boca", "Alfredo David Moreno", "9")]],
      ["c", [g("c", "boca", "Sebastián González", "1"), g("c", "boca", "Diego González", "2")]],
    ]);
    const s = scorersSeen(mixed, [m("a", 3, 0), m("b", 3, 0), m("c", 2, 0), m("d", 2, 0)], "boca");
    const byName = Object.fromEntries(s.scorers.map((r) => [r.player, r.goals]));
    expect(byName).toEqual({ "Martín Palermo": 2, "Guillermo Barros Schelotto": 3, "Alfredo David Moreno": 2, "Diego González": 1, "Sebastián González": 1, "González": 1 });
  });
});
