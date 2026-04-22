import { useEffect, useMemo, useRef, useState } from "react";

import AssistantResponse from "../components/AssistantResponse";
import ChatMessage from "../components/ChatMessage";
import ErrorState from "../components/ErrorState";
import LoadingState from "../components/LoadingState";
import SearchBar from "../components/SearchBar";
import Sidebar from "../components/Sidebar";
import { fetchRecommendations } from "../services/chatApi";
import {
  assistantMessageToResponse,
  createEmptyChat,
  loadActiveChatId,
  loadChats,
  makeChatTitle,
  responseToAssistantMessage,
  saveActiveChatId,
  saveChats,
  sortChats,
  upsertChat,
} from "../services/chatHistory";

const EXAMPLE_PROMPTS = [
  "cheap star wars set",
  "flowers for decoration",
  "lego for small kid",
  "big technic car",
  "architecture landmark for adults",
];

function HomePage() {
  const [query, setQuery] = useState("");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  const [pendingQuery, setPendingQuery] = useState("");
  const [chats, setChats] = useState([]);
  const [activeChatId, setActiveChatId] = useState("");
  const conversationEndRef = useRef(null);

  const activeChat = useMemo(
    () => chats.find((chat) => chat.id === activeChatId) || chats[0] || null,
    [activeChatId, chats]
  );
  const userMessage = activeChat?.messages?.find((message) => message.role === "user") || null;
  const assistantMessage = activeChat?.messages?.find((message) => message.role === "assistant") || null;
  const visibleQuery = loading ? pendingQuery : userMessage?.content || "";
  const response = loading ? null : assistantMessageToResponse(assistantMessage);

  const hasConversation = useMemo(
    () => Boolean(visibleQuery || response || loading || error),
    [error, loading, response, visibleQuery]
  );

  useEffect(() => {
    const savedChats = loadChats();
    const savedActiveChatId = loadActiveChatId();
    const activeExists = savedChats.some((chat) => chat.id === savedActiveChatId);

    if (savedChats.length) {
      setChats(savedChats);
      setActiveChatId(activeExists ? savedActiveChatId : savedChats[0].id);
      return;
    }

    const initialChat = createEmptyChat();
    setChats([initialChat]);
    setActiveChatId(initialChat.id);
    saveChats([initialChat]);
    saveActiveChatId(initialChat.id);
  }, []);

  function scrollToConversationEnd() {
    window.requestAnimationFrame(() => {
      conversationEndRef.current?.scrollIntoView({ behavior: "smooth", block: "end" });
    });
  }

  function commitChats(nextChats, nextActiveChatId = activeChatId) {
    const sortedChats = sortChats(nextChats);
    setChats(sortedChats);
    saveChats(sortedChats);
    if (nextActiveChatId) {
      setActiveChatId(nextActiveChatId);
      saveActiveChatId(nextActiveChatId);
    }
  }

  async function handleSubmit(event) {
    event?.preventDefault();

    const trimmedQuery = query.trim();
    if (!trimmedQuery) {
      setError("Escribe una consulta para buscar sets LEGO.");
      return;
    }

    setLoading(true);
    setError("");
    setPendingQuery(trimmedQuery);

    const shouldReuseActiveChat = activeChat && !activeChat.messages?.some((message) => message.role === "assistant");
    const targetChat = shouldReuseActiveChat ? activeChat : createEmptyChat();
    const now = new Date().toISOString();
    const chatWithUserMessage = {
      ...targetChat,
      title: makeChatTitle(trimmedQuery),
      updatedAt: now,
      messages: [{ role: "user", content: trimmedQuery }],
    };

    commitChats(upsertChat(chats, chatWithUserMessage), chatWithUserMessage.id);
    scrollToConversationEnd();

    try {
      const nextResponse = await fetchRecommendations(trimmedQuery, 10);
      const completedChat = {
        ...chatWithUserMessage,
        updatedAt: new Date().toISOString(),
        messages: [
          { role: "user", content: trimmedQuery },
          responseToAssistantMessage(nextResponse),
        ],
      };
      commitChats(upsertChat(chats, completedChat), completedChat.id);
      scrollToConversationEnd();
    } catch (requestError) {
      setError(requestError.message || "No se pudo completar la recomendacion.");
    } finally {
      setLoading(false);
      setPendingQuery("");
    }
  }

  function handleNewRecommendation() {
    const nextChat = createEmptyChat();
    setQuery("");
    setError("");
    setPendingQuery("");
    setLoading(false);
    commitChats(upsertChat(chats, nextChat), nextChat.id);
  }

  function handleSelectChat(chatId) {
    setQuery("");
    setError("");
    setPendingQuery("");
    setLoading(false);
    setActiveChatId(chatId);
    saveActiveChatId(chatId);
    scrollToConversationEnd();
  }

  function handleDeleteChat(chatId) {
    const nextChats = chats.filter((chat) => chat.id !== chatId);
    if (!nextChats.length) {
      const fallbackChat = createEmptyChat();
      commitChats([fallbackChat], fallbackChat.id);
      return;
    }

    const nextActiveChatId = chatId === activeChat?.id ? nextChats[0].id : activeChat?.id;
    commitChats(nextChats, nextActiveChatId);
  }

  function handleClearHistory() {
    if (!window.confirm("Seguro que deseas limpiar todo el historial local?")) {
      return;
    }

    const nextChat = createEmptyChat();
    setQuery("");
    setError("");
    setPendingQuery("");
    setLoading(false);
    commitChats([nextChat], nextChat.id);
  }

  function handlePromptSelect(prompt) {
    setQuery(prompt);
  }

  return (
    <main className="app-shell">
      <Sidebar
        activeQuery={visibleQuery}
        hasConversation={hasConversation}
        chats={chats}
        activeChatId={activeChat?.id || ""}
        onNewRecommendation={handleNewRecommendation}
        onSelectChat={handleSelectChat}
        onDeleteChat={handleDeleteChat}
        onClearHistory={handleClearHistory}
      />

      <section className="chat-shell">
        <header className="chat-topbar">
          <div>
            <span className="section-kicker">LEGO recommendation assistant</span>
            <h1>Chat de recomendacion curada</h1>
          </div>
          <div className="status-pill">
            <span aria-hidden="true" />
            Backend conectado
          </div>
        </header>

        <div className="conversation-stream">
          <ChatMessage role="assistant">
            <section className="welcome-state">
              <span className="section-kicker">Hola, soy tu asistente LEGO</span>
              <h2>Cu&eacute;ntame qu&eacute; tipo de set buscas y te devuelvo una selecci&oacute;n visual.</h2>
              <p>
                Puedes pedir por tema, presupuesto, edad, dificultad, colecci&oacute;n o uso decorativo.
              </p>
              <div className="suggestion-grid" aria-label="Consultas sugeridas">
                {EXAMPLE_PROMPTS.map((prompt) => (
                  <button
                    key={prompt}
                    className="suggestion-card"
                    type="button"
                    onClick={() => handlePromptSelect(prompt)}
                    disabled={loading}
                  >
                    {prompt}
                  </button>
                ))}
              </div>
            </section>
          </ChatMessage>

          {visibleQuery ? (
            <ChatMessage role="user">
              <p className="user-query">{visibleQuery}</p>
            </ChatMessage>
          ) : null}

          {loading ? (
            <ChatMessage role="assistant">
              <LoadingState />
            </ChatMessage>
          ) : null}

          {!loading && error ? (
            <ChatMessage role="assistant">
              <ErrorState message={error} onRetry={handleSubmit} />
            </ChatMessage>
          ) : null}

          {!loading && !error && response ? (
            <ChatMessage role="assistant">
              <AssistantResponse response={response} />
            </ChatMessage>
          ) : null}

          <div ref={conversationEndRef} />
        </div>

        <div className="composer-dock">
          <SearchBar query={query} onQueryChange={setQuery} onSubmit={handleSubmit} loading={loading} />
        </div>
      </section>
    </main>
  );
}

export default HomePage;
