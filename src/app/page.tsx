import Link from "next/link";
import { currentUser } from "@/lib/auth.ts";
import { getDb } from "@/lib/db/client.ts";
import { datasetSummary } from "@/lib/repo/matches.ts";
import { clubsByFans } from "@/lib/repo/rankings.ts";
import { localVerdict, site } from "@/lib/site.ts";
import { verdict } from "@/lib/domain/stats.ts";
import { Mufometro } from "@/components/Mufometro.tsx";

export default async function Home() {
  const db = getDb();
  const [user, summary, clubs] = [
    await currentUser(),
    datasetSummary(db),
    clubsByFans(db).slice(0, 5),
  ];
  const cfg = site();
  return (
    <>
      {cfg.country === "ar" ? (
        <>
          <section className="hero-ar">
            <div>
              <span className="kicker">
                Fútbol argentino desde {summary.firstSeason ?? 1990}
              </span>
              <h1>{cfg.copy.question}</h1>
              <p className="lead">
                {cfg.copy.lead(
                  summary.matches.toLocaleString(cfg.locale),
                  cfg.footballOf,
                  summary.firstSeason ? ` desde ${summary.firstSeason}` : "",
                )}
              </p>
              <div className="row">
                <Link className="btn" href={user ? "/partidos" : "/registro"}>
                  {user ? "Marcar partidos" : "Sacar mi carnet de hincha"}
                </Link>
                <Link className="btn btn-ghost" href="/rankings">
                  Ver el ranking de aguante
                </Link>
              </div>
            </div>
            <DemoCarnet />
          </section>
          <div className="ticker" aria-hidden>
            <div className="ticker-track">
              {[0, 1].flatMap((k) =>
                [
                  `${summary.matches.toLocaleString(cfg.locale)} partidos`,
                  `Primera desde ${summary.firstSeason ?? 1990}`,
                  "El Ascenso también cuenta",
                  "Copa Argentina",
                  "Libertadores",
                  "Sudamericana",
                  "Superclásico",
                  "Modo Infiltrado",
                  "¿Cábala o mufa?",
                ].map((t) => <span key={`${k}-${t}`}>{t}</span>),
              )}
            </div>
          </div>
        </>
      ) : (
        <section className="hero">
          <h1>{cfg.copy.question}</h1>
          <p className="lead">
            {cfg.copy.lead(
              summary.matches.toLocaleString(cfg.locale),
              cfg.footballOf,
              summary.firstSeason ? ` desde ${summary.firstSeason}` : "",
            )}
          </p>
          <div className="row">
            <Link className="btn" href={user ? "/partidos" : "/registro"}>
              {user ? "Marcar partidos" : "Crear mi carnet de hincha"}
            </Link>
            <Link className="btn btn-ghost" href="/rankings">
              Ver rankings
            </Link>
          </div>
        </section>
      )}

      <section className="grid grid-4 section home-stats">
        <div className="card stat">
          <span className="stat-value">
            {summary.matches.toLocaleString(cfg.locale)}
          </span>
          <span className="stat-label">partidos históricos</span>
        </div>
        <div className="card stat">
          <span className="stat-value">{summary.teams}</span>
          <span className="stat-label">{cfg.clubsLabel}</span>
        </div>
        <div className="card stat">
          <span className="stat-value">{summary.competitions}</span>
          <span className="stat-label">competiciones</span>
        </div>
        <div className="card stat">
          <span className="stat-value">
            {summary.firstSeason ?? "—"}–{summary.lastSeason ?? "—"}
          </span>
          <span className="stat-label">temporadas</span>
        </div>
      </section>

      <section className="section">
        <h2>Cómo funciona</h2>
        <div className="grid grid-3 features">
          {cfg.copy.features.map((f) => (
            <div key={f.title} className="card">
              <h3>{f.title}</h3>
              <p className="muted" style={{ margin: 0 }}>
                {f.text}
              </p>
            </div>
          ))}
        </div>
      </section>

      {clubs.length > 0 && (
        <section className="section card">
          <h2>Clubes con más hinchas en {cfg.brand}</h2>
          <ol>
            {clubs.map((c) => (
              <li key={c.clubId}>
                <Link href={`/rankings/${c.clubId}`}>{c.name}</Link>{" "}
                <span className="muted">
                  · {c.fans} hinchas · {c.attendances} partidos marcados
                </span>
              </li>
            ))}
          </ol>
        </section>
      )}
    </>
  );
}

/** Carnet de muestra para la portada argentina: un hincha cábala con 38 partidos. */
function DemoCarnet() {
  const record = {
    played: 38,
    won: 22,
    drawn: 9,
    lost: 7,
    goalsFor: 61,
    goalsAgainst: 34,
  };
  const v = localVerdict(verdict(record));
  const eff = ((record.won * 3 + record.drawn) / (record.played * 3)) * 100;
  return (
    <div className="demo-carnet" aria-label="Ejemplo de carnet de hincha">
      <div className="dc-top">
        <span className="dc-label">Carnet de hincha</span>
        <span className="dc-num">Nº 000.001</span>
      </div>
      <p className="dc-user">@tu_usuario</p>
      <div className="dc-body">
        <Mufometro value={eff} verdict={v} />
        <div>
          <div className="dc-verdict">{v.label}</div>
          <div className="muted small">{v.description}</div>
        </div>
      </div>
      <div className="dc-stats">
        <div>
          <b>{record.played}</b>
          <span>en la cancha</span>
        </div>
        <div>
          <b>4</b>
          <span>clásicos</span>
        </div>
        <div>
          <b>2</b>
          <span>infiltrado</span>
        </div>
      </div>
      <div className="dc-foot">
        Ejemplo. El tuyo se arma con los partidos que marques.
      </div>
    </div>
  );
}
