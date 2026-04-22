const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || "http://localhost:8000";

export async function fetchRecommendations(query, topK = 10) {
  const response = await fetch(`${API_BASE_URL}/chat/recommend`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify({
      query,
      top_k: topK,
    }),
  });

  if (!response.ok) {
    let message = "The chatbot backend could not process the request.";

    try {
      const errorPayload = await response.json();
      if (typeof errorPayload?.detail === "string") {
        message = errorPayload.detail;
      }
    } catch {
      message = "The chatbot backend returned an unexpected error.";
    }

    throw new Error(message);
  }

  return response.json();
}

