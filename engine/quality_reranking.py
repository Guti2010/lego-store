from __future__ import annotations

from typing import Any

import pandas as pd


PRICE_SENSITIVE_FILTERS = {"min_us_retail_price", "max_us_retail_price"}


def build_quality_lookup(products_df: pd.DataFrame) -> dict[str, dict[str, bool]]:
    if "set_id" not in products_df.columns:
        return {}

    required_columns = {"has_valid_pieces", "has_valid_price"}
    if not required_columns.issubset(products_df.columns):
        return {}

    subset = products_df[["set_id", "has_valid_pieces", "has_valid_price"]].drop_duplicates(subset=["set_id"])
    subset = subset.set_index("set_id")
    return subset.to_dict(orient="index")


def is_price_sensitive_query(applied_filters: dict[str, Any]) -> bool:
    return any(filter_name in applied_filters for filter_name in PRICE_SENSITIVE_FILTERS)


def compute_quality_penalty(
    has_valid_pieces: bool,
    has_valid_price: bool,
    price_sensitive: bool = False,
) -> tuple[float, list[str]]:
    penalty = 0.0
    notes: list[str] = []

    if not has_valid_pieces:
        penalty += 0.06
        notes.append("piece count unavailable")

    if not has_valid_price:
        price_penalty = 0.08 if price_sensitive else 0.03
        penalty += price_penalty
        notes.append("price unavailable")

    return penalty, notes


def apply_quality_reranking(
    results: list[dict[str, Any]],
    quality_lookup: dict[str, dict[str, bool]],
    applied_filters: dict[str, Any],
) -> list[dict[str, Any]]:
    if not results:
        return []

    price_sensitive = is_price_sensitive_query(applied_filters)
    reranked_results: list[dict[str, Any]] = []

    for index, item in enumerate(results):
        candidate = dict(item)
        quality_metadata = quality_lookup.get(str(candidate.get("set_id")), {})
        has_valid_pieces = bool(quality_metadata.get("has_valid_pieces", False))
        has_valid_price = bool(quality_metadata.get("has_valid_price", False))
        penalty, quality_notes = compute_quality_penalty(
            has_valid_pieces=has_valid_pieces,
            has_valid_price=has_valid_price,
            price_sensitive=price_sensitive,
        )

        retrieval_score = float(candidate.get("score") or 0.0)
        candidate["retrieval_score"] = round(retrieval_score, 4)
        candidate["quality_penalty"] = round(penalty, 4)
        candidate["score"] = round(max(retrieval_score - penalty, 0.0), 4)
        candidate["has_valid_pieces"] = has_valid_pieces
        candidate["has_valid_price"] = has_valid_price
        candidate["quality_notes"] = quality_notes
        candidate["_rerank_index"] = index
        reranked_results.append(candidate)

    reranked_results.sort(
        key=lambda item: (
            -float(item.get("score") or 0.0),
            -float(item.get("retrieval_score") or 0.0),
            item.get("_rerank_index", 0),
        )
    )

    for item in reranked_results:
        item.pop("_rerank_index", None)

    return reranked_results


def strip_quality_reranking_fields(results: list[dict[str, Any]]) -> list[dict[str, Any]]:
    internal_fields = {
        "retrieval_score",
        "quality_penalty",
        "quality_notes",
        "has_valid_pieces",
        "has_valid_price",
    }

    cleaned_results: list[dict[str, Any]] = []
    for item in results:
        cleaned_item = {key: value for key, value in item.items() if key not in internal_fields}
        cleaned_results.append(cleaned_item)
    return cleaned_results
