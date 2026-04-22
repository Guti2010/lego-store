function cleanSummaryText(summary = "") {
  return summary
    .replace(/\s+y los filtros inferidos desde tu solicitud\.?/i, ".")
    .replace(/\.\./g, ".")
    .trim();
}

function SummaryPanel({ response }) {
  if (!response) {
    return null;
  }

  const { summary, metadata, items } = response;
  const displaySummary = cleanSummaryText(summary);
  const flags = [
    metadata?.embeddings_used ? "Coincidencia semantica" : null,
    metadata?.diversification_applied ? "Variedad curada" : null,
    metadata?.quality_policy_applied ? "Catalogo depurado" : null,
  ].filter(Boolean);

  return (
    <section className="summary-strip">
      <div className="summary-main">
        <span className="section-kicker">Resumen general</span>
        <h2>{displaySummary}</h2>
      </div>

      <div className="summary-meta">
        <div className="summary-stat">
          <span className="summary-stat-value">{items.length}</span>
          <span className="summary-stat-label">sets encontrados</span>
        </div>

        {flags.length ? (
          <div className="summary-flags">
            {flags.map((flag) => (
              <span key={flag} className="summary-flag">
                {flag}
              </span>
            ))}
          </div>
        ) : null}
      </div>
    </section>
  );
}

export default SummaryPanel;
