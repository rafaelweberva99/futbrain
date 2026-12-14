import { describe, expect, it } from "vitest";
import { verdict } from "../src/lib/domain/stats.ts";
import { localVerdict, site, siteCountry } from "../src/lib/site.ts";

describe("siteCountry", () => {
  it("usa Chile por defecto", () => {
    expect(siteCountry({})).toBe("cl");
    expect(siteCountry({ DATA_DIR: "data" })).toBe("cl");
  });

  it("detecta la versión argentina por DATA_DIR o SITE_COUNTRY", () => {
    expect(siteCountry({ DATA_DIR: "data/ar" })).toBe("ar");
    expect(siteCountry({ DATA_DIR: "/srv/app/data/ar/" })).toBe("ar");
    expect(siteCountry({ SITE_COUNTRY: "AR" })).toBe("ar");
    expect(siteCountry({ SITE_COUNTRY: "cl", DATA_DIR: "data/ar" })).toBe("cl");
  });
});

describe("site", () => {
  it("la versión argentina lleva la licencia y las fuentes que exige CC BY-SA", () => {
    const ar = site({ SITE_COUNTRY: "ar" });
    expect(ar.license?.name).toBe("CC BY-SA 4.0");
    expect(ar.sources.map((s) => s.name)).toEqual(["rhinoah/futbol-argentino-data", "Wikipedia en español", "Wikipedia en inglés", "RSSSF", "Promiedos"]);
    expect(ar.sources[4].detail).toContain("Fuente: Promiedos");
    expect(ar.sources[3].detail).toContain("Osvaldo Gorgazzi");
  });

  it("Chile no cambia", () => {
    const cl = site({});
    expect(cl.locale).toBe("es-CL");
    expect(cl.license).toBeUndefined();
    expect(cl.federation).toBe("ANFP");
  });

  it("Chile conserva sus textos de siempre", () => {
    const { copy } = site({});
    expect(copy.question).toBe("¿Eres cábala o yeta?");
    expect(site({}).brand).toBe("GaleríaStats");
    expect(copy.standLabel).toBe("partidos en la galería");
    expect(copy.lead("1.000", "del fútbol chileno", " desde 1933")).toBe(
      "Marca los partidos de tu club a los que fuiste al estadio y descubre tu efectividad como hincha. Con datos reales de 1.000 partidos del fútbol chileno desde 1933.",
    );
    const v = verdict({ played: 10, won: 1, drawn: 0, lost: 9, goalsFor: 0, goalsAgainst: 0 });
    expect(localVerdict(v, {})).toEqual(v);
  });

  it("Argentina vosea y habla de mufa, no de yeta", () => {
    const env = { SITE_COUNTRY: "ar" };
    const { copy } = site(env);
    expect(copy.question).toBe("¿Sos cábala o mufa?");
    expect(site(env).brand).toBe("TabloStats");
    const all = JSON.stringify({ ...copy, verdicts: Object.values(copy.verdicts) }) + copy.lead("1", "del fútbol argentino", "");
    expect(all).not.toMatch(/galería|[Yy]eta|\beres\b|\btienes\b|\bElige\b/);
    const v = verdict({ played: 10, won: 1, drawn: 0, lost: 9, goalsFor: 0, goalsAgainst: 0 });
    expect(localVerdict(v, env).label).toBe("Mufa total");
  });
});
