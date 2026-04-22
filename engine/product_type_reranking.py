from __future__ import annotations

import re
from typing import Any

import pandas as pd


CONSTRUCTION_INTENT_PATTERNS = [
    r"\bset(?:s)?\b",
    r"\blego\b",
    r"\bconstru(?:ir|ccion|ible|yendo)\b",
    r"\bbuild(?:ing|able)?\b",
    r"\btechnic\b",
    r"\bcreator\b",
    r"\bgrande\b",
    r"\bsencill[oa]\b",
    r"\bpara empezar\b",
    r"\bbeginner\b",
    r"\bstarter\b",
    r"\bpiezas\b",
    r"\bpieces\b",
]

NON_BUILDABLE_CATEGORY_PENALTIES = {
    "gear": 0.14,
    "book": 0.12,
    "collection": 0.08,
    "random": 0.10,
}


def build_product_type_lookup(products_df: pd.DataFrame) -> dict[str, dict[str, str]]:
    if "set_id" not in products_df.columns or "category" not in products_df.columns:
        return {}

    subset = products_df[["set_id", "category"]].drop_duplicates(subset=["set_id"]).set_index("set_id")
    return subset.to_dict(orient="index")


def normalize_label(value: Any) -> str:
    if value is None:
        return ""
    text = str(value).strip().lower()
    if text in {"", "unknown", "none", "nan", "<na>"}:
        return ""
    return text


def is_construction_oriented_query(
    original_query: str,
    clean_query: str,
    applied_filters: dict[str, Any],
) -> bool:
    query_text = f"{original_query} {clean_query}".lower()

    if applied_filters.get("difficulty") is not None:
        return True
    if applied_filters.get("min_pieces") is not None or applied_filters.get("max_pieces") is not None:
        return True
    if str(applied_filters.get("theme", "")).lower() == "technic":
        return True

    return any(re.search(pattern, query_text) for pattern in CONSTRUCTION_INTENT_PATTERNS)


def compute_product_type_penalty(
    category: str,
    construction_oriented: bool,
) -> tuple[float, list[str]]:
    if not construction_oriented:
        return 0.0, []

    normalized_category = normalize_label(category)
    penalty = NON_BUILDABLE_CATEGORY_PENALTIES.get(normalized_category, 0.0)
    if penalty <= 0:
        return 0.0, []

    return penalty, [f"category '{category}' is less build-oriented"]


def apply_product_type_reranking(
    results: list[dict[str, Any]],
    product_type_lookup: dict[str, dict[str, str]],
    original_query: str,
    clean_query: str,
    applied_filters: dict[str, Any],
) -> tuple[list[dict[str, Any]], bool]:
    if not results:
        return [], False

    construction_oriented = is_construction_oriented_query(
        original_query=original_query,
        clean_query=clean_query,
        applied_filters=applied_filters,
    )
    if not construction_oriented:
        return results, False

    reranked_results: list[dict[str, Any]] = []
    for index, item in enumerate(results):
        candidate = dict(item)
        category_metadata = product_type_lookup.get(str(candidate.get("set_id")), {})
        category = str(category_metadata.get("category", ""))
        penalty, type_notes = compute_product_type_penalty(
            category=category,
            construction_oriented=construction_oriented,
        )

        current_score = float(candidate.get("score") or 0.0)
        candidate["product_category"] = category
        candidate["product_type_penalty"] = round(penalty, 4)
        candidate["score"] = round(max(current_score - penalty, 0.0), 4)
        candidate["product_type_notes"] = type_notes
        candidate["_product_type_index"] = index
        reranked_results.append(candidate)

    reranked_results.sort(
        key=lambda item: (
            -float(item.get("score") or 0.0),
            item.get("_product_type_index", 0),
        )
    )

    for item in reranked_results:
        item.pop("_product_type_index", None)

    return reranked_results, True


def strip_product_type_reranking_fields(results: list[dict[str, Any]]) -> list[dict[str, Any]]:
    internal_fields = {
        "product_category",
        "product_type_penalty",
        "product_type_notes",
    }

    cleaned_results: list[dict[str, Any]] = []
    for item in results:
        cleaned_item = {key: value for key, value in item.items() if key not in internal_fields}
        cleaned_results.append(cleaned_item)
    return cleaned_results
