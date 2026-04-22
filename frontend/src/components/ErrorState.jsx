function ErrorState({ message, onRetry }) {
  return (
    <section className="feedback-state feedback-state--error" role="alert">
      <div className="feedback-icon feedback-icon--error" aria-hidden="true" />
      <span className="section-kicker">Conexion interrumpida</span>
      <h2>No pude completar la recomendacion.</h2>
      <p>{message}</p>
      <button className="secondary-button" type="button" onClick={onRetry}>
        Reintentar
      </button>
    </section>
  );
}

export default ErrorState;
