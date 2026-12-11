/**
 * Importa a la base el historial personal de un hincha (los partidos a los que fue) desde una planilla
 * guardada como CSV. Ver el formato en src/lib/ingest/historial.ts.
 *
 * Uso (versión argentina):
 *   DATA_DIR=data/ar DATABASE_PATH=data/ar/galeriastats-ar.db \
 *     node --experimental-strip-types --no-warnings scripts/import-historial.ts historial.csv --club boca-juniors
 *       → solo muestra cómo se mapea cada fila; no escribe nada.
 *   ... historial.csv --usuario davo --guardar
 *       → marca los partidos encontrados como asistencias del usuario (el club sale de su perfil).
 *
 * En Excel: Archivo → Guardar como → «CSV UTF-8». Acepta coma o punto y coma como separador.
 */
import { readFileSync } from "node:fs";
import { openDb } from "../src/lib/db/client.ts";
import { parseCsv } from "../src/lib/ingest/csv.ts";
import { matchHistorialRow, readHistorial, type CandidateMatch } from "../src/lib/ingest/historial.ts";

const args = process.argv.slice(2);
const opt = (name: string) => {
  const i = args.indexOf(name);
  return i >= 0 ? args[i + 1] : undefined;
};
const file = args.find((a, i) => !a.startsWith("--") && !args[i - 1]?.startsWith("--"));
const save = args.includes("--guardar");
const username = opt("--usuario");
if (!file || (!username && !opt("--club")) || (save && !username)) {
  console.error("Uso: import-historial.ts <planilla.csv> (--club <id> | --usuario <usuario> [--guardar])");
  process.exit(1);
}

const db = openDb();
let userId: number | null = null;
let clubId = opt("--club") ?? "";
if (username) {
  const u = db.prepare("SELECT id, club_id FROM users WHERE username = ?").get(username) as
    | { id: number; club_id: string }
    | undefined;
  if (!u) {
    console.error(`No existe el usuario ${username}.`);
    process.exit(1);
  }
  userId = u.id;
  clubId ||= u.club_id;
}
if (!db.prepare("SELECT 1 FROM teams WHERE id = ?").get(clubId)) {
  console.error(`No existe el club ${clubId}.`);
  process.exit(1);
}

const text = readFileSync(file, "utf8").replace(/^﻿/, "");
const firstLine = text.split(/\r?\n/, 1)[0];
const delimiter = (firstLine.match(/;/g)?.length ?? 0) > (firstLine.match(/,/g)?.length ?? 0) ? ";" : ",";
const { rows, errors } = readHistorial(parseCsv(text, delimiter));
for (const e of errors) console.warn(e);

const teamNames = new Map<string, string[]>();
for (const t of db.prepare("SELECT id, name, short_name FROM teams").all() as { id: string; name: string; short_name: string }[]) {
  teamNames.set(t.id, [t.name, t.short_name, t.id.replace(/-/g, " ")]);
}
const names = (id: string) => teamNames.get(id) ?? [id];
const byYear = new Map<number, CandidateMatch[]>();
const stmt = db.prepare(`
  SELECT id, date, home_team_id AS homeId, away_team_id AS awayId, home_goals AS homeGoals, away_goals AS awayGoals,
         competition_id AS competitionId, stage
  FROM matches
  WHERE (home_team_id = ? OR away_team_id = ?) AND home_goals IS NOT NULL AND substr(date, 1, 4) = ?`);
const candidates = (year: number) => {
  if (!byYear.has(year)) byYear.set(year, stmt.all(clubId, clubId, String(year)) as unknown as CandidateMatch[]);
  return byYear.get(year)!;
};

const results = rows.map((r) => matchHistorialRow(r, clubId, candidates, names));
const describe = (r: (typeof results)[number]["row"]) =>
  `fila ${r.line}: ${r.year} ${r.home} ${r.homeGoals}-${r.awayGoals} ${r.away} (${[r.competition, r.round].filter(Boolean).join(", ")})`;
for (const res of results) {
  if (res.status === "ok") {
    const m = res.match;
    console.log(`OK     ${describe(res.row)} → ${m.date} ${m.homeId} ${m.homeGoals}-${m.awayGoals} ${m.awayId} [${m.competitionId}${m.stage ? `, ${m.stage}` : ""}]${res.note ? ` (${res.note})` : ""}`);
  } else if (res.status === "ambiguous") {
    console.log(`DUDA   ${describe(res.row)} → ${res.matches.map((m) => `${m.date} ${m.competitionId}`).join(" o ")}`);
  } else if (res.status === "skipped") {
    console.log(`SALTA  ${describe(res.row)}: ${res.reason}`);
  } else {
    console.log(`FALTA  ${describe(res.row)}: ${res.reason}`);
  }
}

const ok = results.filter((r) => r.status === "ok");
const count = (s: string) => results.filter((r) => r.status === s).length;
console.log(
  `\n${rows.length} filas: ${ok.length} encontradas, ${count("ambiguous")} con duda, ${count("not-found")} sin encontrar, ${count("skipped")} salteadas.`,
);

if (save && userId !== null) {
  const ins = db.prepare(
    "INSERT INTO attendances (user_id, match_id, mode) VALUES (?, ?, 'propia') ON CONFLICT(user_id, match_id) DO NOTHING",
  );
  let added = 0;
  db.exec("BEGIN");
  for (const r of ok) if (r.status === "ok") added += Number(ins.run(userId, r.match.id).changes);
  db.exec("COMMIT");
  console.log(`${added} asistencias nuevas para ${username} (las que ya tenía quedan como estaban).`);
} else if (!save) {
  console.log("No se escribió nada. Con --usuario <usuario> --guardar se marcan como asistencias.");
}
