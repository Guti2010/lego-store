import ResultCard from "./ResultCard";

function ResultsGrid({ items }) {
  if (!items?.length) {
    return (
      <section className="feedback-state">
        <div className="feedback-icon" aria-hidden="true" />
        <span className="section-kicker">Sin coincidencias claras</span>
        <h2>No encontre sets suficientemente alineados.</h2>
        <p>Prueba mencionar un tema, rango de edad, presupuesto, tamano o estilo de construccion.</p>
      </section>
    );
  }

  return (
    <section className="results-section">
      <div className="section-heading">
        <span className="section-kicker">Top 10 curado</span>
        <h2>Sets recomendados para esta busqueda</h2>
      </div>

      <div className="results-grid">
        {items.slice(0, 10).map((item, index) => (
          <ResultCard key={`${item.set_id || item.name}-${index}`} item={item} index={index} />
        ))}
      </div>
    </section>
  );
}

export default ResultsGrid;
