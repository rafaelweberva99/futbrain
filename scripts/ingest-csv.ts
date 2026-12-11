/**
 * Carga el catálogo y los partidos en formato CSV canónico de <DATA_DIR>/matches/*.csv.
 * No toca la ingesta chilena (scripts/ingest.ts, Football.TXT).
 * Idempotente: reejecutarlo actualiza los registros existentes.
 *
 * Uso (versión argentina): npm run data:ingest:ar
 *   equivale a DATA_DIR=data/ar DATABASE_PATH=data/ar/galeriastats-ar.db node ... scripts/ingest-csv.ts
 */
import { createHash } from "node:crypto";
import { existsSync, readdirSync, readFileSync } from "node:fs";
import path from "node:path";
import { openDb } from "../src/lib/db/client.ts";
import { matchId } from "../src/lib/domain/normalize.ts";
import { dataDir, ensureTeam, loadCatalog, readJson } from "../src/lib/ingest/catalog.ts";
import { parseCsv } from "../src/lib/ingest/csv.ts";
import { readCsvMatches } from "../src/lib/ingest/matchesCsv.ts";
import { applyCorrections, loadCorrections } from "../src/lib/ingest/quality.ts";

const { csv: cfg } = readJson<{ csv: { id: string; country: string } }>("sources.json");
const matchesDir = path.join(dataDir(), "matches");
const files = existsSync(matchesDir) ? readdirSync(matchesDir).filter((f) => f.endsWith(".csv")).sort() : [];
if (!files.length) {
  console.error(`No hay CSV de partidos en ${path.relative(process.cwd(), matchesDir)}/`);
  process.exit(1);
}

const db = openDb();
const resolver = loadCatalog(db);
const competitions = new Set(readJson<{ id: string }[]>("catalog/competitions.json").map((c) => c.id));
const unknownTeams = new Map<string, number>();

function teamId(name: string, country: string | null): string {
  if (country && country !== cfg.country) return ensureTeam(db, name, false, country);
  const known = resolver.resolve(name);
  if (known) return known;
  unknownTeams.set(name, (unknownTeams.get(name) ?? 0) + 1);
  return ensureTeam(db, name, true);
}

const upsert = db.prepare(`
  INSERT INTO matches (id, date, season, competition_id, tournament, stage, home_team_id, away_team_id,
                       home_goals, away_goals, home_pens, away_pens, venue_id, is_final, source, source_ref)
  VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, NULL, ?, ?, ?)
  ON CONFLICT(id) DO UPDATE SET season = excluded.season, competition_id = excluded.competition_id,
    tournament = excluded.tournament, stage = excluded.stage, home_goals = excluded.home_goals,
    away_goals = excluded.away_goals, home_pens = excluded.home_pens, away_pens = excluded.away_pens,
    is_final = excluded.is_final, source = excluded.source, source_ref = excluded.source_ref`);

let total = 0;
let errorCount = 0;
const seen = new Map<string, string>();
db.exec("BEGIN");
try {
  for (const file of files) {
    const text = readFileSync(path.join(matchesDir, file), "utf8").replace(/^﻿/, "");
    const parsed = readCsvMatches(parseCsv(text), competitions);
    for (const e of parsed.errors) console.warn(`${file} ${e}`);
    errorCount += parsed.errors.length;

    let loaded = 0;
    for (const m of parsed.matches) {
      const home = teamId(m.home, m.homeCountry);
      const away = teamId(m.away, m.awayCountry);
      const id = matchId(m.date, home, away);
      const ref = `${file}${m.sourceRef ? `#${m.sourceRef}` : ""}`;
      if (seen.has(id)) console.warn(`${file} partido duplicado ${id} (ya estaba en ${seen.get(id)}); gana el último`);
      seen.set(id, ref);
      upsert.run(id, m.date, m.season, m.competition, m.tournament, m.stage, home, away,
        m.homeGoals, m.awayGoals, m.homePens, m.awayPens, m.isFinal ? 1 : 0, cfg.id, ref);
      loaded++;
    }
    db.prepare("INSERT INTO ingestion_runs (source, file, sha256, rows_read, rows_loaded) VALUES (?, ?, ?, ?, ?)").run(
      cfg.id,
      file,
      createHash("sha256").update(text).digest("hex"),
      parsed.matches.length + parsed.skipped + parsed.errors.length,
      loaded,
    );
    total += loaded;
    console.log(`${file.padEnd(28)} ${String(loaded).padStart(5)} partidos (${parsed.skipped} sin resultado, ${parsed.errors.length} con errores)`);
  }
  db.exec("COMMIT");
} catch (e) {
  db.exec("ROLLBACK");
  throw e;
}

const corrections = loadCorrections();
const applied = applyCorrections(db, corrections, (n) => resolver.resolve(n));
console.log(`\nTotal: ${total} partidos cargados; ${errorCount} filas con errores; ${applied} de ${corrections.length} correcciones aplicadas.`);
if (unknownTeams.size) {
  console.log(`${unknownTeams.size} clubes fuera del catálogo (creados automáticamente; agrega alias en ${path.relative(process.cwd(), dataDir())}/catalog/teams.json si corresponde):`);
  console.log([...unknownTeams.entries()].sort().map(([n, c]) => `${n} (${c})`).join(", "));
}
