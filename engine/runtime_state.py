from __future__ import annotations

from typing import Any

try:
    from .catalog_repository import count_products, ensure_catalog_database
    from .recommendation_service import get_text_retrieval_engine
    from .semantic_embeddings import clear_embedding_cache, get_embedding_model
    from .text_retrieval import DEFAULT_RETRIEVAL_MODE, embeddings_used_for_mode
except ImportError:
    from catalog_repository import count_products, ensure_catalog_database
    from recommendation_service import get_text_retrieval_engine
    from semantic_embeddings import clear_embedding_cache, get_embedding_model
    from text_retrieval import DEFAULT_RETRIEVAL_MODE, embeddings_used_for_mode


def refresh_engine_index(
    retrieval_mode: str = DEFAULT_RETRIEVAL_MODE,
    warm_embedding_model: bool = True,
) -> dict[str, Any]:
    ensure_catalog_database()
    clear_embedding_cache()
    get_text_retrieval_engine.cache_clear()

    engine = get_text_retrieval_engine(retrieval_mode)
    if warm_embedding_model and embeddings_used_for_mode(retrieval_mode):
        get_embedding_model()

    return {
        "retrieval_mode": engine.retrieval_mode,
        "products_indexed": len(engine.products_df),
        "active_products": count_products(active_only=True),
        "embeddings_used": embeddings_used_for_mode(retrieval_mode),
    }
