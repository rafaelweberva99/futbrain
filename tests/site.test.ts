import { describe, expect, it } from "vitest";
import { site, siteCountry } from "../src/lib/site.ts";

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
    expect(ar.sources.map((s) => s.name)).toEqual(["rhinoah/futbol-argentino-data", "Wikipedia en español", "RSSSF"]);
    expect(ar.sources[2].detail).toContain("Osvaldo Gorgazzi");
  });

  it("Chile no cambia", () => {
    const cl = site({});
    expect(cl.locale).toBe("es-CL");
    expect(cl.license).toBeUndefined();
    expect(cl.federation).toBe("ANFP");
  });
});
