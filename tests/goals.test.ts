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
  const matches = [
    { id: "m1", homeGoals: 2, awayGoals: 1 },
    { id: "m2", homeGoals: 2, awayGoals: 0 },
    { id: "m3", homeGoals: 0, awayGoals: 0 },
    { id: "m4", homeGoals: 1, awayGoals: 0 },
  ];

  it("cuenta solo los goles del club, con los en contra aparte y al final", () => {
    const s = scorersSeen(goals, matches, "boca");
    expect(s.scorers).toEqual([
      { player: "Darío Benedetto", goals: 2, penalties: 1 },
      { player: "Mauro Zárate", goals: 1, penalties: 0 },
      { player: "En contra", goals: 1, penalties: 0 },
    ]);
  });

  it("un 0-0 cuenta como partido con detalle; uno con goles sin cargar, no", () => {
    const s = scorersSeen(goals, matches, "boca");
    expect(s.withData).toBe(3);
    expect(s.total).toBe(4);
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
    const s = scorersSeen(mixed, [{ id: "a", homeGoals: 3, awayGoals: 0 }, { id: "b", homeGoals: 2, awayGoals: 0 }, { id: "c", homeGoals: 2, awayGoals: 0 }, { id: "d", homeGoals: 2, awayGoals: 0 }], "boca");
    const byName = Object.fromEntries(s.scorers.map((r) => [r.player, r.goals]));
    expect(byName).toEqual({ "Martín Palermo": 2, "Guillermo Barros Schelotto": 3, "Alfredo David Moreno": 2, "Diego González": 1, "Sebastián González": 1, "González": 1 });
  });
});
