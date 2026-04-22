import { useMemo, useState } from "react";

const WHATSAPP_PHONE = "50684100813";

function formatPrice(value) {
  if (typeof value !== "number" || value <= 0) {
    return null;
  }

  return `$${value.toFixed(2)}`;
}

function formatAge(value) {
  if (typeof value !== "number" || value <= 0) {
    return null;
  }

  return `${Math.trunc(value)}+`;
}

function formatPieces(value) {
  if (typeof value !== "number" || value <= 0) {
    return null;
  }

  return `${Math.trunc(value).toLocaleString("en-US")} piezas`;
}

function buildWhatsAppUrl(item) {
  const name = item.name || "este set";
  const setId = item.set_id || "sin ID";
  const price = formatPrice(item.us_retail_price);
  const message = price
    ? `Hola, me interesa este set LEGO: ${name} (ID: ${setId}). Precio de referencia: ${price}. Me pueden brindar mas informacion?`
    : `Hola, me interesa este set LEGO: ${name} (ID: ${setId}). Me pueden brindar mas informacion?`;

  return `https://wa.me/${WHATSAPP_PHONE}?text=${encodeURIComponent(message)}`;
}

function compactReason(text) {
  if (!text) {
    return "Seleccionado por similitud con tu busqueda y senales del catalogo.";
  }

  const reasonIndex = text.indexOf("Motivo:");
  if (reasonIndex >= 0) {
    return text.slice(reasonIndex + "Motivo:".length).trim();
  }

  return text;
}

function ResultCard({ item, index }) {
  const [imageFailed, setImageFailed] = useState(false);

  const stats = useMemo(
    () =>
      [
        { label: "Precio", value: formatPrice(item.us_retail_price) },
        { label: "Edad", value: formatAge(item.agerange_min) },
        { label: "Piezas", value: formatPieces(item.pieces) },
      ].filter((stat) => stat.value),
    [item.agerange_min, item.pieces, item.us_retail_price]
  );
  const whatsappUrl = useMemo(() => buildWhatsAppUrl(item), [item]);
  const reason = useMemo(() => compactReason(item.text), [item.text]);

  return (
    <article className="result-card" style={{ animationDelay: `${index * 60}ms` }}>
      <div className="result-image-wrap">
        <span className="result-rank-badge">{String(index + 1).padStart(2, "0")}</span>
        {!imageFailed && item.image_url ? (
          <img
            className="result-image"
            src={item.image_url}
            alt={item.name || "LEGO set"}
            loading="lazy"
            onError={() => setImageFailed(true)}
          />
        ) : (
          <div className="result-image-fallback">
            <span>{item.theme || "LEGO"}</span>
          </div>
        )}
      </div>

      <div className="result-card-body">
        <div className="result-card-main">
          <div className="result-card-topline">
            <span className="result-theme">{item.theme || "Tema desconocido"}</span>
          </div>

          <h3>{item.name || "Set sin nombre"}</h3>

          <p className="result-subtheme">
            {item.subtheme && item.subtheme !== "Unknown" ? item.subtheme : "Subtema no especificado"}
          </p>

          <dl className={`stat-grid ${stats.length < 3 ? "stat-grid--partial" : ""}`}>
            {stats.map((stat) => (
              <div key={stat.label} className="stat-pill">
                <dt>{stat.label}</dt>
                <dd>{stat.value}</dd>
              </div>
            ))}
          </dl>

          <div className="result-reason">
            <span>Por que encaja</span>
            <p>{reason}</p>
          </div>
        </div>

        <a className="whatsapp-button" href={whatsappUrl} target="_blank" rel="noreferrer">
          <span className="whatsapp-glyph" aria-hidden="true">
            WA
          </span>
          Consultar por WhatsApp
        </a>
      </div>
    </article>
  );
}

export default ResultCard;
