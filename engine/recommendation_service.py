from __future__ import annotations

import argparse
import json
from functools import lru_cache
from numbers import Real
from typing import Any

import pandas as pd

try:
    from .diversification import diversify_results
    from .product_type_reranking import (
        apply_product_type_reranking,
        build_product_type_lookup,
        strip_product_type_reranking_fields,
    )
    from .quality_reranking import (
        apply_quality_reranking,
        build_quality_lookup,
        strip_quality_reranking_fields,
    )
    from .query_parser import ParsedIntent, parse_user_query
    from .text_retrieval import (
        DEFAULT_RETRIEVAL_MODE,
        RETRIEVAL_MODE_ALIASES,
        TextRetrievalEngine,
        embeddings_used_for_mode,
        normalize_retrieval_mode,
        score_weights_for_mode,
    )
except ImportError:
    from diversification import diversify_results
    from product_type_reranking import (
        apply_product_type_reranking,
        build_product_type_lookup,
        strip_product_type_reranking_fields,
    )
    from quality_reranking import apply_quality_reranking, build_quality_lookup, strip_quality_reranking_fields
    from query_parser import ParsedIntent, parse_user_query
    from text_retrieval import (
        DEFAULT_RETRIEVAL_MODE,
        RETRIEVAL_MODE_ALIASES,
        TextRetrievalEngine,
        embeddings_used_for_mode,
        normalize_retrieval_mode,
        score_weights_for_mode,
    )


@lru_cache(maxsize=4)
def get_text_retrieval_engine(retrieval_mode: str = DEFAULT_RETRIEVAL_MODE) -> TextRetrievalEngine:
    return TextRetrievalEngine.from_catalog(retrieval_mode=retrieval_mode)


def dataframe_to_records(results_df: pd.DataFrame) -> list[dict[str, Any]]:
    if results_df.empty:
        return []

    records = results_df.to_dict(orient="records")
    sanitized_records: list[dict[str, Any]] = []

    for record in records:
        sanitized_record: dict[str, Any] = {}
        for key, value in record.items():
            if pd.isna(value):
                sanitized_record[key] = None
            elif key in {
                "score",
                "final_score",
                "tfidf_score",
                "dense_score",
                "semantic_score",
                "metadata_bonus",
                "display_bonus",
            } and isinstance(value, Real):
                sanitized_record[key] = round(float(value), 4)
            else:
                sanitized_record[key] = value
        sanitized_records.append(sanitized_record)

    return sanitized_records


def build_general_explanation(
    parsed_intent: ParsedIntent,
    results_count: int,
    diversify: bool,
    quality_reranking: bool,
    product_type_reranking: bool,
    embeddings_used: bool,
) -> str:
    semantic_note = " y un score semantico denso" if embeddings_used else ""

    if results_count == 0:
        return (
            "No se encontraron sets que cumplan la intencion detectada. "
            "Conviene relajar filtros o ampliar la consulta textual."
        )

    filters_dict = parsed_intent.filters_as_dict()
    if filters_dict:
        filter_names = ", ".join(filters_dict.keys())
        quality_note = " y un ajuste suave por calidad de metadata" if quality_reranking else ""
        product_type_note = " y por tipo de producto" if product_type_reranking else ""
        diversification_note = (
            ", y luego se aplico una diversificacion suave por subtema y tema."
            if diversify
            else "."
        )
        return (
            "Los resultados se generaron combinando la consulta limpia "
            f"'{parsed_intent.clean_query}' con filtros estructurados sobre {filter_names}"
            f"{semantic_note}"
            f"{quality_note}"
            f"{product_type_note}"
            f"{diversification_note}"
        )

    quality_note = " y un ajuste suave por calidad de metadata" if quality_reranking else ""
    product_type_note = " y por tipo de producto" if product_type_reranking else ""
    diversification_note = ", y luego se aplico una diversificacion suave." if diversify else "."
    return (
        "Los resultados se generaron usando retrieval textual sobre los campos principales del catalogo, "
        f"con la consulta limpia '{parsed_intent.clean_query}'"
        f"{semantic_note}{quality_note}{product_type_note}{diversification_note}"
    )


def recommend_from_text(
    user_query: str,
    top_k: int = 10,
    diversify: bool = True,
    apply_quality_policy: bool = True,
    apply_product_type_policy: bool = True,
    engine: TextRetrievalEngine | None = None,
    retrieval_mode: str = "hybrid",
) -> dict[str, Any]:
    parsed_intent = parse_user_query(user_query)
    resolved_retrieval_mode = normalize_retrieval_mode(retrieval_mode)
    score_weights = score_weights_for_mode(resolved_retrieval_mode)
    embeddings_used = embeddings_used_for_mode(resolved_retrieval_mode)
    retrieval_engine = engine or get_text_retrieval_engine(resolved_retrieval_mode)
    candidate_pool_size = max(top_k * 4, 30) if (diversify or apply_quality_policy or apply_product_type_policy) else top_k
    results_df = retrieval_engine.search(
        parsed_intent.clean_query,
        filters=parsed_intent.filters,
        top_k=candidate_pool_size,
    )
    result_records = dataframe_to_records(results_df)

    if apply_quality_policy:
        quality_lookup = build_quality_lookup(retrieval_engine.products_df)
        result_records = apply_quality_reranking(
            result_records,
            quality_lookup=quality_lookup,
            applied_filters=parsed_intent.filters_as_dict(),
        )

    product_type_policy_applied = False
    if apply_product_type_policy:
        product_type_lookup = build_product_type_lookup(retrieval_engine.products_df)
        result_records, product_type_policy_applied = apply_product_type_reranking(
            result_records,
            product_type_lookup=product_type_lookup,
            original_query=parsed_intent.original_query,
            clean_query=parsed_intent.clean_query,
            applied_filters=parsed_intent.filters_as_dict(),
        )

    if diversify:
        result_records = diversify_results(result_records, top_k=top_k)
    else:
        result_records = result_records[:top_k]

    result_records = strip_quality_reranking_fields(result_records)
    result_records = strip_product_type_reranking_fields(result_records)

    return {
        "user_query": user_query,
        "parsed_intent": parsed_intent.to_dict(),
        "applied_filters": parsed_intent.filters_as_dict(),
        "explanation": build_general_explanation(
            parsed_intent,
            len(result_records),
            diversify=diversify,
            quality_reranking=apply_quality_policy,
            product_type_reranking=product_type_policy_applied,
            embeddings_used=embeddings_used,
        ),
        "retrieval_mode": resolved_retrieval_mode,
        "tfidf_weight": score_weights["tfidf"],
        "dense_weight": score_weights["dense"],
        "metadata_weight": score_weights["metadata"],
        "embeddings_used": embeddings_used,
        "semantic_weight": score_weights["dense"],
        "diversification_applied": diversify,
        "quality_policy_applied": apply_quality_policy,
        "product_type_policy_applied": product_type_policy_applied,
        "results": result_records,
    }


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Text recommendation service for the LEGO catalog.")
    parser.add_argument("--query", required=True, help="Natural-language user query.")
    parser.add_argument("--top-k", type=int, default=10, help="Number of recommendations to return.")
    parser.add_argument(
        "--retrieval-mode",
        choices=list(RETRIEVAL_MODE_ALIASES),
        default="hybrid",
        help="tfidf keeps the lexical baseline; hybrid mixes TF-IDF and dense embeddings; semantic_dense prioritizes dense embeddings.",
    )
    parser.add_argument("--no-diversify", action="store_true", help="Disable result diversification.")
    parser.add_argument("--no-quality-policy", action="store_true", help="Disable metadata-quality reranking.")
    parser.add_argument("--no-product-type-policy", action="store_true", help="Disable build-oriented category reranking.")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    response = recommend_from_text(
        args.query,
        top_k=args.top_k,
        diversify=not args.no_diversify,
        apply_quality_policy=not args.no_quality_policy,
        apply_product_type_policy=not args.no_product_type_policy,
        retrieval_mode=args.retrieval_mode,
    )
    print(json.dumps(response, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
