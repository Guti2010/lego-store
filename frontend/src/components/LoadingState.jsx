function LoadingState() {
  return (
    <section className="results-section" aria-live="polite">
      <div className="section-heading">
        <span className="section-kicker">Buscando en catalogo</span>
        <h2>Comparando sets, temas y senales de coleccion.</h2>
      </div>

      <div className="results-grid">
        {Array.from({ length: 6 }).map((_, index) => (
          <div key={index} className="result-card result-card--loading">
            <div className="loading-image shimmer" />
            <div className="result-card-body">
              <div className="loading-line shimmer loading-line--short" />
              <div className="loading-line shimmer" />
              <div className="loading-pill-row">
                <div className="loading-pill shimmer" />
                <div className="loading-pill shimmer" />
                <div className="loading-pill shimmer" />
              </div>
              <div className="loading-line shimmer" />
              <div className="loading-line shimmer loading-line--short" />
            </div>
          </div>
        ))}
      </div>
    </section>
  );
}

export default LoadingState;
