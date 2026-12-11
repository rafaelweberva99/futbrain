import { describe, expect, it } from "vitest";
import { parseCsv } from "../src/lib/ingest/csv.ts";
import { matchHistorialRow, nameScore, readHistorial, type CandidateMatch } from "../src/lib/ingest/historial.ts";

const NAMES: Record<string, string[]> = {
  "boca-juniors": ["Boca Juniors", "Boca", "boca juniors"],
  "river-plate": ["River Plate", "River", "river plate"],
  talleres: ["Talleres", "Talleres", "talleres"],
  "velez-sarsfield": ["Vélez Sarsfield", "Vélez", "velez sarsfield"],
  "athletico-paranaense-bra": ["Athletico Paranaense", "Athletico Paranaense", "athletico paranaense bra"],
  "argentinos-juniors": ["Argentinos Juniors", "Argentinos", "argentinos juniors"],
};
const names = (id: string) => NAMES[id] ?? [id];

const m = (id: string, date: string, homeId: string, awayId: string, hg: number, ag: number, comp: string): CandidateMatch => ({
  id,
  date,
  homeId,
  awayId,
  homeGoals: hg,
  awayGoals: ag,
  competitionId: comp,
  stage: null,
});

const MATCHES: CandidateMatch[] = [
  m("a", "2018-11-11", "boca-juniors", "river-plate", 2, 2, "copa-libertadores"),
  m("b", "2021-12-08", "talleres", "boca-juniors", 0, 0, "copa-argentina"),
  m("c", "2019-05-12", "velez-sarsfield", "boca-juniors", 0, 0, "copa-de-la-liga"),
  m("d", "2019-05-16", "boca-juniors", "velez-sarsfield", 0, 0, "copa-de-la-liga"),
  m("e", "2019-07-31", "boca-juniors", "athletico-paranaense-bra", 2, 0, "copa-libertadores"),
];
const byYear = (y: number) => MATCHES.filter((x) => x.date.startsWith(String(y)));

function rowsOf(csv: string) {
  return readHistorial(parseCsv(csv, ";")).rows;
}

describe("historial de cancha", () => {
  it("lee la planilla de davo (punto y coma, con tildes en las columnas)", () => {
    const { rows, errors } = readHistorial(
      parseCsv("Año;Local;Resultado;Visitante;Competencia;Ronda\n2018;Boca;2-2;River Plate;Libertadores;Final\n;;;;;\n", ";"),
    );
    expect(errors).toEqual([]);
    expect(rows).toEqual([
      { line: 2, year: 2018, home: "Boca", away: "River Plate", homeGoals: 2, awayGoals: 2, competition: "Libertadores", round: "Final" },
    ]);
  });

  it("avisa si falta una columna obligatoria", () => {
    expect(readHistorial([{ Año: "2018", Local: "Boca" }]).errors[0]).toMatch(/resultado/);
  });

  it("reconoce rivales escritos con abreviaturas", () => {
    expect(nameScore("Atl. Paranaense (BRA)", NAMES["athletico-paranaense-bra"])).toBeGreaterThanOrEqual(0.5);
    expect(nameScore("Argentinos Jrs.", NAMES["argentinos-juniors"])).toBe(1);
    expect(nameScore("Vélez", NAMES["river-plate"])).toBe(0);
  });

  it("encuentra el partido, también con local y visitante invertidos", () => {
    const [final, copa] = rowsOf("Año;Local;Resultado;Visitante;Competencia\n2018;Boca;2-2;River Plate;Libertadores\n2021;Boca;0-0;Talleres;Copa Argentina");
    const r1 = matchHistorialRow(final, "boca-juniors", byYear, names);
    expect(r1.status === "ok" && r1.match.id).toBe("a");
    const r2 = matchHistorialRow(copa, "boca-juniors", byYear, names);
    expect(r2.status === "ok" && r2.match.id).toBe("b");
    expect(r2.status === "ok" && r2.note).toMatch(/invertidos/);
  });

  it("en ida y vuelta con el mismo resultado decide por quién fue local", () => {
    const [row] = rowsOf("Año;Local;Resultado;Visitante;Competencia\n2019;Boca;0-0;Vélez;Copa Superliga");
    const r = matchHistorialRow(row, "boca-juniors", byYear, names);
    expect(r.status === "ok" && r.match.id).toBe("d");
  });

  it("saltea amistosos y explica cuando el resultado no coincide", () => {
    const [amistoso, mal] = rowsOf(
      "Año;Local;Resultado;Visitante;Competencia\n2017;Boca;1-0;Villarreal;Amistoso\n2019;Boca;3-0;Atl. Paranaense;Libertadores",
    );
    expect(matchHistorialRow(amistoso, "boca-juniors", byYear, names).status).toBe("skipped");
    const r = matchHistorialRow(mal, "boca-juniors", byYear, names);
    expect(r.status).toBe("not-found");
    expect(r.status === "not-found" && r.reason).toMatch(/2019-07-31 2-0/);
  });
});
