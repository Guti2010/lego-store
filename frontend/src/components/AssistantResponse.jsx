import ResultsGrid from "./ResultsGrid";
import SummaryPanel from "./SummaryPanel";

function AssistantResponse({ response }) {
  return (
    <div className="assistant-response">
      <div className="assistant-response-intro">
        <span className="section-kicker">Respuesta del asistente</span>
        <h2>Seleccion curada para tu busqueda</h2>
      </div>

      <SummaryPanel response={response} />
      <ResultsGrid items={response.items || []} />
    </div>
  );
}

export default AssistantResponse;
