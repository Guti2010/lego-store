function formatChatTime(value) {
  if (!value) return "";
  const date = new Date(value);
  if (Number.isNaN(date.getTime())) return "";
  return date.toLocaleDateString("es-CR", {
    month: "short",
    day: "numeric",
    hour: "2-digit",
    minute: "2-digit",
  });
}

function Sidebar({
  activeQuery,
  hasConversation,
  chats = [],
  activeChatId,
  onNewRecommendation,
  onSelectChat,
  onDeleteChat,
  onClearHistory,
}) {
  const savedChats = chats.filter((chat) => chat.messages?.length);

  return (
    <aside className="sidebar">
      <div className="sidebar-brand">
        <span className="brand-brick">LEGO</span>
        <div>
          <strong>Set Finder</strong>
          <span>AI collectible assistant</span>
        </div>
      </div>

      <button className="new-chat-button" type="button" onClick={onNewRecommendation}>
        <span aria-hidden="true">+</span>
        Nueva recomendacion
      </button>

      <div className="sidebar-section">
        <span className="sidebar-label">Sesion actual</span>
        <div className="history-item history-item--active">
          <span>{hasConversation ? activeQuery || "Recomendacion LEGO" : "Sin busqueda activa"}</span>
        </div>
      </div>

      <div className="sidebar-section sidebar-section--muted">
        <div className="sidebar-section-heading">
          <span className="sidebar-label">Historial local</span>
          {savedChats.length ? (
            <button className="history-clear-button" type="button" onClick={onClearHistory}>
              Limpiar
            </button>
          ) : null}
        </div>

        {savedChats.length ? (
          <div className="history-list">
            {savedChats.map((chat) => {
              const isActive = chat.id === activeChatId;
              return (
                <div key={chat.id} className={`history-item ${isActive ? "history-item--active" : ""}`}>
                  <button className="history-select-button" type="button" onClick={() => onSelectChat(chat.id)}>
                    <span>{chat.title || "Recomendacion LEGO"}</span>
                    <small>{formatChatTime(chat.updatedAt)}</small>
                  </button>
                  <button
                    className="history-delete-button"
                    type="button"
                    aria-label={`Borrar ${chat.title || "chat"}`}
                    onClick={() => onDeleteChat(chat.id)}
                  >
                    X
                  </button>
                </div>
              );
            })}
          </div>
        ) : (
          <div className="history-placeholder">Las busquedas guardadas apareceran aqui.</div>
        )}
      </div>
    </aside>
  );
}

export default Sidebar;
