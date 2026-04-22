function SearchBar({ query, onQueryChange, onSubmit, loading }) {
  function handleKeyDown(event) {
    if (event.key === "Enter" && !event.shiftKey) {
      event.preventDefault();
      onSubmit(event);
    }
  }

  return (
    <form className="search-form" onSubmit={onSubmit}>
      <div className="search-input-wrap">
        <label className="sr-only" htmlFor="chat-query">
          Consulta para el recomendador LEGO
        </label>
        <textarea
          id="chat-query"
          className="search-input"
          placeholder="Pregunta por un set, por ejemplo: display set for collectors"
          rows={1}
          value={query}
          onChange={(event) => onQueryChange(event.target.value)}
          onKeyDown={handleKeyDown}
          disabled={loading}
        />

        <button
          className="attachment-button"
          type="button"
          title="Entrada de imagen preparada para una fase futura"
          aria-label="Entrada de imagen preparada para una fase futura"
          disabled
        >
          +
        </button>

        <button className="send-button" type="submit" disabled={loading || !query.trim()} aria-label="Enviar consulta">
          <span aria-hidden="true" />
        </button>
      </div>

    </form>
  );
}

export default SearchBar;
