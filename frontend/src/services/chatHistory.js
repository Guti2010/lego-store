const CHAT_HISTORY_KEY = "lego_chat_history_v1";
const ACTIVE_CHAT_KEY = "lego_active_chat_id_v1";
const MAX_CHATS = 40;

function createId() {
  if (window.crypto?.randomUUID) {
    return window.crypto.randomUUID();
  }
  return `chat-${Date.now()}-${Math.random().toString(16).slice(2)}`;
}

function safeParse(value, fallback) {
  try {
    return JSON.parse(value);
  } catch {
    return fallback;
  }
}

export function createEmptyChat() {
  const now = new Date().toISOString();
  return {
    id: createId(),
    title: "Nueva recomendacion",
    createdAt: now,
    updatedAt: now,
    messages: [],
  };
}

export function makeChatTitle(query) {
  const normalized = query.trim().replace(/\s+/g, " ");
  if (!normalized) return "Nueva recomendacion";
  return normalized.length > 46 ? `${normalized.slice(0, 43)}...` : normalized;
}

export function sortChats(chats) {
  return [...chats].sort((a, b) => new Date(b.updatedAt).getTime() - new Date(a.updatedAt).getTime());
}

export function upsertChat(chats, chat) {
  const withoutCurrent = chats.filter((item) => item.id !== chat.id);
  return sortChats([chat, ...withoutCurrent]).slice(0, MAX_CHATS);
}

export function loadChats() {
  if (typeof window === "undefined") return [];
  const parsed = safeParse(window.localStorage.getItem(CHAT_HISTORY_KEY), []);
  if (!Array.isArray(parsed)) return [];

  return sortChats(
    parsed
      .filter((chat) => chat?.id)
      .map((chat) => ({
        id: chat.id,
        title: chat.title || "Nueva recomendacion",
        createdAt: chat.createdAt || new Date().toISOString(),
        updatedAt: chat.updatedAt || chat.createdAt || new Date().toISOString(),
        messages: Array.isArray(chat.messages) ? chat.messages : [],
      }))
  ).slice(0, MAX_CHATS);
}

export function saveChats(chats) {
  if (typeof window === "undefined") return;
  window.localStorage.setItem(CHAT_HISTORY_KEY, JSON.stringify(sortChats(chats).slice(0, MAX_CHATS)));
}

export function loadActiveChatId() {
  if (typeof window === "undefined") return "";
  return window.localStorage.getItem(ACTIVE_CHAT_KEY) || "";
}

export function saveActiveChatId(chatId) {
  if (typeof window === "undefined") return;
  window.localStorage.setItem(ACTIVE_CHAT_KEY, chatId);
}

export function assistantMessageToResponse(message) {
  if (!message) return null;
  return {
    summary: message.summary || "",
    applied_filters_text: message.applied_filters_text || "",
    items: message.items || [],
    metadata: message.metadata || {},
  };
}

export function responseToAssistantMessage(response) {
  return {
    role: "assistant",
    summary: response.summary || "",
    applied_filters_text: response.applied_filters_text || "",
    items: response.items || [],
    metadata: response.metadata || {},
  };
}
