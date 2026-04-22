from __future__ import annotations

import os
from typing import Any

import numpy as np
import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity

os.environ.setdefault("TRANSFORMERS_NO_TF", "1")
os.environ.setdefault("USE_TF", "0")
os.environ.setdefault("USE_FLAX", "0")


MODEL_NAME = "all-MiniLM-L6-v2"
EMBEDDING_MODEL = None
SENTENCE_TRANSFORMER_CLASS = None
PRODUCT_EMBEDDINGS: np.ndarray | None = None
PRODUCT_INDEX: list[Any] | None = None
PRODUCT_SIGNATURE: tuple[Any, ...] | None = None


SEMANTIC_FIELDS = [
    ("Name", "name"),
    ("Theme", "theme"),
    ("Subtheme", "subtheme"),
    ("Theme group", "theme_group"),
    ("Category", "category"),
    ("Description", "description"),
    ("Difficulty", "difficulty"),
    ("Age group", "age_group_label"),
]

DISPLAY_FRIENDLY_THEMES = {
    "advanced models",
    "architecture",
    "art",
    "brickheadz",
    "bricklink",
    "creator expert",
    "icons",
    "ideas",
}

DISPLAY_FRIENDLY_THEME_GROUPS = {
    "art and crafts",
    "model making",
}

DISPLAY_FRIENDLY_SUBTHEME_TERMS = {
    "architect",
    "botanical",
    "fairground collection",
    "landmark",
    "landmarks",
    "modular buildings collection",
    "sculptures",
    "skylines",
    "ultimate collector",
    "winter village collection",
}

DISPLAY_FRIENDLY_NAME_TERMS = {
    "botanical",
    "bouquet",
    "collectable",
    "collectible",
    "collection",
    "collector",
    "collectors",
    "decor",
    "display",
    "floral",
    "flower",
    "flowers",
    "landmark",
    "sculpture",
    "showpiece",
}

FLORAL_NAME_TERMS = {
    "botanical",
    "bouquet",
    "floral",
    "flower",
    "flowers",
}


def clean_text_value(value: object) -> str:
    if value is None or pd.isna(value):
        return ""

    text = str(value).strip()
    if text.lower() in {"", "unknown", "nan", "none", "<na>"}:
        return ""
    return " ".join(text.split())


def normalized_text_value(value: object) -> str:
    return clean_text_value(value).lower()


def contains_any_term(text: str, terms: set[str]) -> bool:
    return any(term in text for term in terms)


def numeric_value(value: object) -> float | None:
    if value is None or pd.isna(value):
        return None
    try:
        return float(value)
    except (TypeError, ValueError):
        return None


def build_display_semantic_tags(row: pd.Series) -> list[str]:
    name = normalized_text_value(row.get("name"))
    theme = normalized_text_value(row.get("theme"))
    subtheme = normalized_text_value(row.get("subtheme"))
    theme_group = normalized_text_value(row.get("theme_group"))
    category = normalized_text_value(row.get("category"))
    difficulty = normalized_text_value(row.get("difficulty"))
    age_group = normalized_text_value(row.get("age_group_label"))
    pieces = numeric_value(row.get("pieces"))
    has_floral_term = contains_any_term(name, FLORAL_NAME_TERMS) or contains_any_term(subtheme, FLORAL_NAME_TERMS)
    has_display_context = (
        theme in DISPLAY_FRIENDLY_THEMES
        or theme_group in DISPLAY_FRIENDLY_THEME_GROUPS
        or age_group == "adult"
        or difficulty in {"advanced", "expert"}
        or "display" in name
        or "botanical" in subtheme
    )

    tags: list[str] = []

    if age_group == "adult":
        tags.append("adult display set")
    if theme in DISPLAY_FRIENDLY_THEMES:
        tags.append("premium display model")
    if theme == "architecture":
        tags.append("architecture landmark display showpiece")
    if theme == "art":
        tags.append("wall art decorative display")
    if theme_group in DISPLAY_FRIENDLY_THEME_GROUPS:
        tags.append("showpiece model")
    if contains_any_term(subtheme, DISPLAY_FRIENDLY_SUBTHEME_TERMS):
        tags.append("decorative collector model")
    if has_floral_term and has_display_context:
        tags.append("flower flowers floral botanical decorative arrangement")
    if contains_any_term(name, DISPLAY_FRIENDLY_NAME_TERMS):
        tags.append("display collectible decorative")
    if difficulty in {"advanced", "expert"} and category == "normal" and pieces is not None and pieces >= 500:
        tags.append("collector showpiece")

    return tags


def build_semantic_document(row: pd.Series) -> str:
    parts: list[str] = []
    for label, column in SEMANTIC_FIELDS:
        value = clean_text_value(row.get(column))
        if value:
            parts.append(f"{label}: {value}")
    display_tags = build_display_semantic_tags(row)
    if display_tags:
        parts.append(f"Display fit: {', '.join(display_tags)}")
    return ". ".join(parts)


def get_embedding_model() -> Any:
    global EMBEDDING_MODEL, SENTENCE_TRANSFORMER_CLASS

    if EMBEDDING_MODEL is not None:
        return EMBEDDING_MODEL

    if SENTENCE_TRANSFORMER_CLASS is None:
        try:
            from sentence_transformers import SentenceTransformer
        except ImportError as exc:
            raise ImportError(
                "sentence-transformers is required for dense retrieval. "
                "Install backend requirements before using retrieval_mode='hybrid' or 'semantic_dense'."
            ) from exc
        SENTENCE_TRANSFORMER_CLASS = SentenceTransformer

    EMBEDDING_MODEL = SENTENCE_TRANSFORMER_CLASS(MODEL_NAME)
    return EMBEDDING_MODEL


def clear_embedding_cache(clear_model: bool = False) -> None:
    global EMBEDDING_MODEL, PRODUCT_EMBEDDINGS, PRODUCT_INDEX, PRODUCT_SIGNATURE

    PRODUCT_EMBEDDINGS = None
    PRODUCT_INDEX = None
    PRODUCT_SIGNATURE = None
    if clear_model:
        EMBEDDING_MODEL = None


def catalog_signature(products_df: pd.DataFrame) -> tuple[Any, ...]:
    if "set_id" in products_df.columns:
        return (len(products_df), tuple(products_df["set_id"].astype("string").fillna("").tolist()))
    return (len(products_df), tuple(products_df.index.tolist()))


def build_product_embeddings(products_df: pd.DataFrame) -> tuple[np.ndarray, list[Any]]:
    documents = products_df.apply(build_semantic_document, axis=1).tolist()
    model = get_embedding_model()
    embeddings = model.encode(
        documents,
        batch_size=64,
        convert_to_numpy=True,
        normalize_embeddings=True,
        show_progress_bar=False,
    )
    return embeddings.astype("float32"), list(products_df.index)


def get_product_embeddings(
    products_df: pd.DataFrame,
    force_rebuild: bool = False,
) -> tuple[np.ndarray, list[Any]]:
    global PRODUCT_EMBEDDINGS, PRODUCT_INDEX, PRODUCT_SIGNATURE

    signature = catalog_signature(products_df)
    if (
        not force_rebuild
        and PRODUCT_EMBEDDINGS is not None
        and PRODUCT_INDEX is not None
        and PRODUCT_SIGNATURE == signature
    ):
        return PRODUCT_EMBEDDINGS, PRODUCT_INDEX

    PRODUCT_EMBEDDINGS, PRODUCT_INDEX = build_product_embeddings(products_df)
    PRODUCT_SIGNATURE = signature
    return PRODUCT_EMBEDDINGS, PRODUCT_INDEX


def embed_query(query: str) -> np.ndarray:
    model = get_embedding_model()
    embedding = model.encode(
        [query],
        convert_to_numpy=True,
        normalize_embeddings=True,
        show_progress_bar=False,
    )
    return embedding.astype("float32")


def dense_scores_for_products(query: str, products_df: pd.DataFrame) -> np.ndarray:
    if not query.strip():
        return np.zeros(len(products_df), dtype=float)

    product_embeddings, _ = get_product_embeddings(products_df)
    query_embedding = embed_query(query)
    scores = cosine_similarity(query_embedding, product_embeddings).ravel()
    return np.maximum(scores, 0.0)


def search_with_dense_embeddings(
    query: str,
    products_df: pd.DataFrame,
    top_k: int = 50,
) -> pd.DataFrame:
    scores = dense_scores_for_products(query, products_df)
    if top_k <= 0:
        return pd.DataFrame(columns=list(products_df.columns) + ["dense_score"])

    top_positions = np.argsort(-scores)[:top_k]
    results_df = products_df.iloc[top_positions].copy()
    results_df["dense_score"] = scores[top_positions].round(4)
    return results_df.reset_index(drop=True)
