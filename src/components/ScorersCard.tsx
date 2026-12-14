import type { ScorerSeen, ScorersSummary } from "@/lib/domain/goals.ts";

const VISIBLE = 10;

function ScorerItem({ s, pos, max }: { s: ScorerSeen; pos: number; max: number }) {
  return (
    <li className={s.player === "En contra" ? "own" : undefined}>
      <span className="scorer-pos">{pos}</span>
      <span className="scorer-name">
        {s.player}
        {s.penalties > 0 && <span className="muted small"><span className="sep"> · </span>{s.penalties} de penal</span>}
      </span>
      <span className="scorer-bar" aria-hidden>
        <span style={{ width: `${(s.goals / max) * 100}%` }} />
      </span>
      <span className="scorer-goals">{s.goals}</span>
    </li>
  );
}

/**
 * Tabla de goleadores (la de la planilla de davo): los 10 primeros a la vista y el resto plegado.
 * `missingNote` explica cuántos partidos no tienen el detalle de goles; `emptyText`, qué decir si no hay goles.
 */
export function ScorersCard({
  title,
  scorers,
  summary,
  emptyText,
  missingNote,
  limit = 40,
}: {
  title: string;
  scorers: ScorersSummary;
  summary: string;
  emptyText: string;
  missingNote?: string;
  limit?: number;
}) {
  const list = scorers.scorers.slice(0, limit);
  const max = list[0]?.goals ?? 1;
  const first = list.slice(0, VISIBLE);
  const rest = list.slice(VISIBLE);
  return (
    <section className="card scorers">
      <div className="row" style={{ justifyContent: "space-between", alignItems: "baseline" }}>
        <h2 style={{ margin: 0 }}>{title}</h2>
        <span className="muted small">{summary}</span>
      </div>
      {list.length === 0 ? (
        <p className="muted">{emptyText}</p>
      ) : (
        <>
          <ol className="scorer-list">
            {first.map((s, i) => (
              <ScorerItem key={s.player} s={s} pos={i + 1} max={max} />
            ))}
          </ol>
          {rest.length > 0 && (
            <details className="more">
              <summary>Ver {rest.length} más</summary>
              <ol className="scorer-list">
                {rest.map((s, i) => (
                  <ScorerItem key={s.player} s={s} pos={VISIBLE + i + 1} max={max} />
                ))}
              </ol>
            </details>
          )}
        </>
      )}
      {missingNote && (
        <p className="muted small" style={{ margin: "12px 0 0" }}>
          {missingNote}
        </p>
      )}
    </section>
  );
}
