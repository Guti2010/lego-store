from __future__ import annotations

import logging
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

from backend.admin_routes import router as admin_router
from engine.chatbot_formatter import format_chatbot_response
from engine.recommendation_service import recommend_from_text
from engine.runtime_state import refresh_engine_index
from engine.text_retrieval import DEFAULT_RETRIEVAL_MODE


logger = logging.getLogger(__name__)


class ChatRecommendRequest(BaseModel):
    query: str = Field(..., min_length=1, description="Natural-language user query.")
    top_k: int = Field(10, ge=1, le=20, description="Number of recommendations to return.")


class ChatbotItem(BaseModel):
    set_id: str | None = None
    name: str | None = None
    theme: str | None = None
    subtheme: str | None = None
    us_retail_price: float | None = None
    agerange_min: float | None = None
    pieces: int | None = None
    score: float | None = None
    final_score: float | None = None
    tfidf_score: float | None = None
    dense_score: float | None = None
    metadata_bonus: float | None = None
    image_url: str | None = None
    text: str


class ChatRecommendResponse(BaseModel):
    user_query: str
    top_k: int
    summary: str
    applied_filters_text: str
    items: list[ChatbotItem]
    metadata: dict[str, Any]


app = FastAPI(
    title="LEGO Chatbot Backend",
    version="0.1.0",
    description="Minimal FastAPI backend for the LEGO recommendation chatbot.",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
        "http://localhost:3000",
        "http://127.0.0.1:3000",
    ],
    allow_credentials=True,
    allow_methods=["GET", "POST", "OPTIONS"],
    allow_headers=["*"],
)

app.include_router(admin_router)


@app.get("/health")
def health() -> dict[str, str]:
    return {
        "status": "ok",
        "service": "lego-chatbot-backend",
    }


@app.on_event("startup")
def warm_recommendation_dependencies() -> None:
    refresh_engine_index(DEFAULT_RETRIEVAL_MODE)


@app.post("/chat/recommend", response_model=ChatRecommendResponse)
def chat_recommend(payload: ChatRecommendRequest) -> ChatRecommendResponse:
    try:
        recommendation_response = recommend_from_text(payload.query, top_k=payload.top_k)
        chatbot_response = format_chatbot_response(recommendation_response)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    except Exception as exc:
        logger.exception("Recommendation engine failed.")
        raise HTTPException(status_code=500, detail="Recommendation engine failed.") from exc

    return ChatRecommendResponse(
        user_query=payload.query,
        top_k=payload.top_k,
        summary=chatbot_response["summary"],
        applied_filters_text=chatbot_response["applied_filters_text"],
        items=chatbot_response["items"],
        metadata={
            "parsed_intent": recommendation_response.get("parsed_intent", {}),
            "applied_filters": recommendation_response.get("applied_filters", {}),
            "explanation": recommendation_response.get("explanation", ""),
            "retrieval_mode": recommendation_response.get("retrieval_mode", "hybrid"),
            "tfidf_weight": recommendation_response.get("tfidf_weight", 0.0),
            "dense_weight": recommendation_response.get("dense_weight", 0.0),
            "metadata_weight": recommendation_response.get("metadata_weight", 0.0),
            "embeddings_used": recommendation_response.get("embeddings_used", False),
            "semantic_weight": recommendation_response.get("semantic_weight", 0.0),
            "diversification_applied": recommendation_response.get("diversification_applied", False),
            "quality_policy_applied": recommendation_response.get("quality_policy_applied", False),
            "product_type_policy_applied": recommendation_response.get("product_type_policy_applied", False),
        },
    )
