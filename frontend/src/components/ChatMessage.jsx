function ChatMessage({ role, children }) {
  const isUser = role === "user";

  return (
    <article className={`chat-message chat-message--${role}`}>
      <div className="message-avatar" aria-hidden="true">
        {isUser ? "TU" : "AI"}
      </div>
      <div className="message-content">{children}</div>
    </article>
  );
}

export default ChatMessage;
