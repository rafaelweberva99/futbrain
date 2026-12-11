import { describe, expect, it } from "vitest";
import { parseCsv } from "../src/lib/ingest/csv.ts";
import { readCsvMatches } from "../src/lib/ingest/matchesCsv.ts";

const comps = new Set(["primera-division", "copa-argentina"]);
const read = (body: string) =>
  readCsvMatches(parseCsv(`date,competition,home,away,home_goals,away_goals,home_pens,away_pens,is_final,season\n${body}`), comps);

describe("CSV canónico de partidos", () => {
  it("carga un partido válido y deriva la temporada de la fecha", () => {
    const r = read("2024-09-21,primera-division,River Plate,Boca Juniors,1,0,,,,");
    expect(r.errors).toEqual([]);
    expect(r.matches[0]).toMatchObject({ season: 2024, homeGoals: 1, awayGoals: 0, homePens: null, isFinal: false });
  });

  it("respeta la temporada explícita y acepta finales con penales", () => {
    const r = read("2025-01-10,copa-argentina,Estudiantes,Vélez,1,1,4,3,si,2024");
    expect(r.errors).toEqual([]);
    expect(r.matches[0]).toMatchObject({ season: 2024, homePens: 4, awayPens: 3, isFinal: true });
  });

  it("omite partidos sin resultado sin marcarlos como error", () => {
    const r = read("2026-02-15,primera-division,Racing,Independiente,,,,,,");
    expect(r).toMatchObject({ matches: [], skipped: 1, errors: [] });
  });

  it.each([
    ["21/09/2024,primera-division,River,Boca,1,0,,,,", "fecha inválida"],
    ["2024-02-30,primera-division,River,Boca,1,0,,,,", "fecha inválida"],
    ["2024-09-21,liga-x,River,Boca,1,0,,,,", "competición desconocida"],
    ["2024-09-21,primera-division,River,River,1,0,,,,", "mismo club"],
    ["2024-09-21,primera-division,River,Boca,1,,,,,", "un solo equipo"],
    ["2024-09-21,primera-division,River,Boca,2,1,4,3,,", "no empatado"],
    ["2024-09-21,primera-division,River,Boca,1,1,3,3,,", "penales empatados"],
    ["2024-09-21,primera-division,River,Boca,-1,0,,,,", "enteros"],
    ["2024-09-21,primera-division,River,Boca,1,0,,,quizas,", "is_final"],
  ])("rechaza %s", (row, msg) => {
    const r = read(row);
    expect(r.matches).toEqual([]);
    expect(r.errors[0]).toContain(msg);
  });

  it("reporta columnas obligatorias faltantes", () => {
    const r = readCsvMatches(parseCsv("fecha,local,visita\n2024-01-01,A,B"), comps);
    expect(r.errors[0]).toContain("faltan columnas obligatorias");
  });
});
