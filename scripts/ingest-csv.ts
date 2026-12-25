/**
 * Carga el catálogo y los partidos en formato CSV canónico de <DATA_DIR>/matches/*.csv.
 * No toca la ingesta chilena (scripts/ingest.ts, Football.TXT).
 * Idempotente: reejecutarlo actualiza los registros existentes y borra los partidos de esta fuente
 * (source = sources.json → csv.id) que ya no están en ningún CSV, salvo los que tengan asistencias.
 * Si existe <DATA_DIR>/verified.csv (columnas id,witness), marca verified = 1 en esos partidos y 0 en el
 * resto de esta fuente: son los confirmados por una segunda fuente (ver scripts/ar/build_verified.py).
 * Si existe <DATA_DIR>/goals/*.csv, recarga los goles de esta fuente (ver scripts/ar/wiki_goals.py y rsssf_goals.py).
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

// fromSeason (opcional): el sitio solo muestra temporadas desde ese año; las anteriores quedan en los CSV
// (incompletas) y se cargan cuando se baje el valor.
const { csv: cfg } = readJson<{ csv: { id: string; country: string; fromSeason?: number } }>("sources.json");
const fromSeason = cfg.fromSeason ?? 0;
let older = 0;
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
let pruned = 0;
let verified = 0;
let goalsLoaded = 0;
db.exec("BEGIN");
try {
  for (const file of files) {
    const text = readFileSync(path.join(matchesDir, file), "utf8").replace(/^﻿/, "");
    const parsed = readCsvMatches(parseCsv(text), competitions);
    for (const e of parsed.errors) console.warn(`${file} ${e}`);
    errorCount += parsed.errors.length;

    let loaded = 0;
    for (const m of parsed.matches) {
      if (m.season < fromSeason) {
        older++;
        continue;
      }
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

  // Partidos de esta fuente que ya no vienen en ningún CSV (club renombrado, fecha corregida, fila quitada).
  const stale = (db.prepare("SELECT id FROM matches WHERE source = ?").all(cfg.id) as { id: string }[])
    .map((r) => r.id)
    .filter((id) => !seen.has(id));
  const hasAttendance = db.prepare("SELECT 1 FROM attendances WHERE match_id = ? LIMIT 1");
  const del = db.prepare("DELETE FROM matches WHERE id = ?");
  const kept = stale.filter((id) => hasAttendance.get(id));
  for (const id of stale) if (!kept.includes(id)) del.run(id);
  pruned = stale.length - kept.length;
  if (kept.length) console.warn(`${kept.length} partidos ya no están en los CSV pero tienen asistencias; no se borran: ${kept.join(", ")}`);

  const verifiedPath = path.join(dataDir(), "verified.csv");
  if (existsSync(verifiedPath)) {
    const rows = parseCsv(readFileSync(verifiedPath, "utf8").replace(/^\uFEFF/, ""));
    if (rows.length && !("id" in rows[0])) throw new Error(`${verifiedPath}: falta la columna id`);
    db.prepare("UPDATE matches SET verified = 0 WHERE source = ?").run(cfg.id);
    const mark = db.prepare("UPDATE matches SET verified = 1 WHERE id = ? AND source = ?");
    const missing: string[] = [];
    for (const r of rows) {
      const id = r.id?.trim();
      if (!id) continue;
      if (Number(mark.run(id, cfg.id).changes)) verified++;
      else missing.push(id);
    }
    missing.splice(0, missing.length, ...missing.filter((id) => Number(id.slice(0, 4)) >= fromSeason));
    if (missing.length) console.warn(`verified.csv: ${missing.length} ids no están en la base: ${missing.slice(0, 10).join(", ")}${missing.length > 10 ? ", …" : ""}`);
  }
  // Goles: <DATA_DIR>/goals/*.csv (match_id,team_id,player,minute,kind,source_ref), ver scripts/ar/wiki_goals.py y rsssf_goals.py; cada lado de un partido (los goles de un equipo) sale del primer archivo por orden alfabético que lo tenga.
  const goalsDir = path.join(dataDir(), "goals");
  const goalFiles = existsSync(goalsDir) ? readdirSync(goalsDir).filter((f) => f.endsWith(".csv")).sort() : [];
  if (goalFiles.length) {
    db.prepare("DELETE FROM goals WHERE source = ?").run(cfg.id);
    const insGoal = db.prepare(
      "INSERT INTO goals (match_id, team_id, player, minute, kind, source, source_ref) SELECT ?, ?, ?, ?, ?, ?, ? WHERE EXISTS (SELECT 1 FROM matches WHERE id = ?)",
    );
    let missingGoals = 0;
    // Los goles de cada equipo en un partido salen de un solo archivo (el primero en orden alfabético), para no
    // duplicarlos. Un archivo trae los goles de un equipo solo si están completos (tantos como su marcador).
    const owner = new Map<string, string>();
    for (const file of goalFiles) {
      for (const g of parseCsv(readFileSync(path.join(goalsDir, file), "utf8").replace(/^\uFEFF/, ""))) {
        if (!g.match_id) continue;
        const side = `${g.match_id}|${g.team_id}`;
        if ((owner.get(side) ?? file) !== file) continue;
        owner.set(side, file);
        const r = insGoal.run(g.match_id, g.team_id, g.player, g.minute || null, g.kind || "gol", cfg.id, `${file}#${g.source_ref ?? ""}`, g.match_id);
        if (Number(r.changes)) goalsLoaded++;
        else missingGoals++;
      }
    }
    if (missingGoals) console.warn(`goals/: ${missingGoals} goles de partidos que no están en la base`);
  }
  db.exec("COMMIT");
} catch (e) {
  db.exec("ROLLBACK");
  throw e;
}

// Colores de clubes que no están en el catálogo (rivales de copas, clubes de ascenso): catalog/colors.json.
if (existsSync(path.join(dataDir(), "catalog/colors.json"))) {
  const colors = readJson<Record<string, [string, string]>>("catalog/colors.json");
  const upColor = db.prepare("UPDATE teams SET color_primary = ?, color_secondary = ? WHERE id = ?");
  for (const [id, [primary, secondary]] of Object.entries(colors)) upColor.run(primary, secondary, id);
}

const corrections = loadCorrections();
const applied = applyCorrections(db, corrections, (n) => resolver.resolve(n));
if (older) console.log(`\n${older} partidos anteriores a la temporada ${fromSeason} no se cargan (sources.json → fromSeason).`);
console.log(`\nTotal: ${total} partidos cargados; ${errorCount} filas con errores; ${applied} de ${corrections.length} correcciones aplicadas; ${pruned} partidos obsoletos borrados; ${verified} verificados con segunda fuente; ${goalsLoaded} goles.`);
if (unknownTeams.size) {
  console.log(`${unknownTeams.size} clubes fuera del catálogo (creados automáticamente; agrega alias en ${path.relative(process.cwd(), dataDir())}/catalog/teams.json si corresponde):`);
  console.log([...unknownTeams.entries()].sort().map(([n, c]) => `${n} (${c})`).join(", "));
}
