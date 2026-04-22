from __future__ import annotations

import argparse
import csv
import json
import math
import re
import sys
from pathlib import Path
from typing import Any

import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from engine.recommendation_service import recommend_from_text
from engine.catalog_repository import load_catalog_dataframe
from engine.text_retrieval import TextRetrievalEngine
from evaluation.evaluate_recommender import DEFAULT_QUERIES


RETRIEVAL_MODES = ["tfidf", "hybrid", "semantic_dense"]

DEFAULT_WEIGHT_GRID = [
    {"tfidf": 0.45, "dense": 0.40, "metadata": 0.15},
    {"tfidf": 0.35, "dense": 0.50, "metadata": 0.15},
    {"tfidf": 0.30, "dense": 0.55, "metadata": 0.15},
    {"tfidf": 0.25, "dense": 0.60, "metadata": 0.15},
    {"tfidf": 0.20, "dense": 0.65, "metadata": 0.15},
    {"tfidf": 0.40, "dense": 0.50, "metadata": 0.10},
    {"tfidf": 0.30, "dense": 0.50, "metadata": 0.20},
    {"tfidf": 0.50, "dense": 0.35, "metadata": 0.15},
    {"tfidf": 0.55, "dense": 0.30, "metadata": 0.15},
]

QUERY_PROFILES: dict[str, dict[str, Any]] = {
    "q01": {
        "tags": ["tema/franquicia", "nino/adulto", "tamano/dificultad"],
        "required_any": ["technic"],
        "strong_any": ["car", "vehicle", "truck", "racing"],
        "constraints": {"min_pieces": 500, "age_group_any": ["adult"]},
    },
    "q02": {
        "tags": ["tema/franquicia", "precio"],
        "required_any": ["star wars"],
        "strong_any": ["star wars"],
        "constraints": {"max_price": 50},
    },
    "q03": {
        "tags": ["nino/adulto"],
        "strong_any": ["duplo", "toddler", "starter", "junior", "beginner"],
        "positive_any": ["city", "friends", "classic", "kids"],
        "constraints": {"max_age": 6, "age_group_any": ["child"]},
    },
    "q04": {
        "tags": ["tema/franquicia"],
        "strong_any": ["car", "cars", "vehicle", "vehicles", "truck", "racing", "speed"],
    },
    "q05": {
        "tags": ["tema/franquicia"],
        "strong_any": ["spaceship", "spacecraft", "starship", "space", "rocket", "shuttle"],
        "positive_any": ["star wars", "galaxy", "mars"],
    },
    "q06": {
        "tags": ["tamano/dificultad"],
        "strong_any": ["expert", "advanced", "collector", "complex", "detailed"],
        "constraints": {"min_pieces": 500, "difficulty_any": ["advanced", "expert"]},
    },
    "q07": {
        "tags": ["tema/franquicia", "nino/adulto"],
        "required_any": ["architecture"],
        "constraints": {"age_group_any": ["adult"]},
    },
    "q08": {
        "tags": ["tema/franquicia", "tamano/dificultad"],
        "strong_any": ["castle", "fortress", "knight", "medieval"],
        "constraints": {"min_pieces": 500},
    },
    "q09": {
        "tags": ["tema/franquicia", "precio"],
        "required_any": ["harry potter"],
        "strong_any": ["hogwarts", "wizard", "potter"],
        "constraints": {"max_price": 50},
    },
    "q10": {
        "tags": ["decoracion/display"],
        "strong_any": ["flower", "flowers", "floral", "bouquet", "botanical", "plant"],
        "positive_any": ["display", "decor", "art"],
    },
    "q11": {
        "tags": ["tema/franquicia", "nino/adulto"],
        "strong_any": ["train", "trains", "railway", "locomotive"],
        "positive_any": ["collector", "display"],
        "constraints": {"age_group_any": ["adult", "teen"]},
    },
    "q12": {
        "tags": ["tema/franquicia", "nino/adulto"],
        "strong_any": ["dinosaur", "dinosaurs", "jurassic"],
        "constraints": {"max_age": 12},
    },
    "q13": {
        "tags": ["tema/franquicia", "precio"],
        "required_any": ["technic"],
        "strong_any": ["car", "vehicle", "truck", "racing"],
        "constraints": {"max_price": 80},
    },
    "q14": {
        "tags": ["nino/adulto"],
        "strong_any": ["starter", "duplo", "junior", "beginner", "gift"],
        "constraints": {"max_age": 5, "age_group_any": ["child"]},
    },
    "q15": {
        "tags": ["tema/franquicia"],
        "required_any": ["city"],
        "strong_any": ["police", "station", "patrol"],
    },
    "q16": {
        "tags": ["tema/franquicia", "nino/adulto", "tamano/dificultad"],
        "required_any": ["technic"],
        "strong_any": ["car", "vehicle", "racing"],
        "constraints": {"min_pieces": 500, "age_group_any": ["adult"]},
    },
    "q17": {
        "tags": ["tema/franquicia", "precio"],
        "required_any": ["star wars"],
        "constraints": {"max_price": 50},
    },
    "q18": {
        "tags": ["nino/adulto"],
        "strong_any": ["duplo", "toddler", "starter", "junior", "beginner"],
        "constraints": {"max_age": 6, "age_group_any": ["child"]},
    },
    "q19": {
        "tags": ["tamano/dificultad"],
        "strong_any": ["expert", "advanced", "complex", "challenging", "detailed"],
        "constraints": {"min_pieces": 500, "difficulty_any": ["advanced", "expert"]},
    },
    "q20": {
        "tags": ["tema/franquicia"],
        "strong_any": ["spaceship", "spacecraft", "starship", "space", "rocket", "shuttle"],
        "positive_any": ["star wars", "galaxy"],
    },
    "q21": {
        "tags": ["decoracion/display", "nino/adulto"],
        "strong_any": ["display", "collector", "collectors", "collectible", "collection", "showcase", "art"],
        "positive_any": ["architecture", "icons", "flower", "botanical"],
        "constraints": {"age_group_any": ["adult", "teen"]},
    },
    "q22": {
        "tags": ["tema/franquicia", "precio"],
        "strong_any": ["car", "cars", "vehicle", "truck", "racing"],
        "constraints": {"max_price": 80},
    },
    "q23": {
        "tags": ["tema/franquicia"],
        "required_any": ["harry potter"],
        "strong_any": ["castle", "hogwarts"],
    },
    "q24": {
        "tags": ["tema/franquicia"],
        "strong_any": ["train", "trains", "railway", "locomotive"],
        "positive_any": ["minifig", "minifigures", "passenger"],
    },
    "q25": {
        "tags": ["tema/franquicia", "nino/adulto", "decoracion/display"],
        "required_any": ["architecture"],
        "strong_any": ["landmark", "building", "skyline"],
        "constraints": {"age_group_any": ["adult"]},
    },
    "q26": {
        "tags": ["nino/adulto", "tamano/dificultad"],
        "strong_any": ["starter", "beginner", "easy", "junior", "duplo"],
        "constraints": {"max_pieces": 250, "difficulty_any": ["beginner"]},
    },
    "q27": {
        "tags": ["decoracion/display"],
        "strong_any": ["flower", "flowers", "floral", "bouquet", "botanical", "plant"],
        "positive_any": ["display", "decor", "art", "icons"],
    },
}


def normalize_text(value: Any) -> str:
    if value is None or pd.isna(value):
        return ""
    text = str(value).strip().lower()
    if text in {"", "unknown", "nan", "none", "<na>"}:
        return ""
    text = re.sub(r"[^a-z0-9]+", " ", text)
    return re.sub(r"\s+", " ", text).strip()


def contains_phrase(text: str, phrase: str) -> bool:
    normalized_phrase = normalize_text(phrase)
    if not normalized_phrase:
        return False
    return re.search(rf"\b{re.escape(normalized_phrase)}\b", text) is not None


def parse_float(value: Any) -> float | None:
    if value is None or pd.isna(value):
        return None
    try:
        number = float(value)
    except (TypeError, ValueError):
        return None
    if math.isnan(number):
        return None
    return number


def load_product_metadata(products_path: Path | None = None) -> dict[str, dict[str, Any]]:
    products_df = pd.read_csv(products_path) if products_path else load_catalog_dataframe(active_only=True)
    metadata: dict[str, dict[str, Any]] = {}
    for record in products_df.to_dict(orient="records"):
        metadata[str(record.get("set_id"))] = record
    return metadata


def merge_item_metadata(item: dict[str, Any], product_metadata: dict[str, dict[str, Any]]) -> dict[str, Any]:
    merged = dict(product_metadata.get(str(item.get("set_id")), {}))
    merged.update({key: value for key, value in item.items() if value is not None})
    return merged


def build_candidate_text(item: dict[str, Any]) -> str:
    fields = [
        "name",
        "theme",
        "subtheme",
        "theme_group",
        "category",
        "description",
        "difficulty",
        "age_group_label",
        "reason",
    ]
    return " ".join(normalize_text(item.get(field)) for field in fields).strip()


def constraint_summary(profile: dict[str, Any], item: dict[str, Any]) -> tuple[int, int]:
    constraints = profile.get("constraints", {})
    if not constraints:
        return 0, 0

    met = 0
    total = 0

    price = parse_float(item.get("us_retail_price"))
    age = parse_float(item.get("agerange_min"))
    pieces = parse_float(item.get("pieces"))
    difficulty = normalize_text(item.get("difficulty"))
    age_group = normalize_text(item.get("age_group_label"))

    if "max_price" in constraints:
        total += 1
        if price is not None and price > 0 and price <= float(constraints["max_price"]):
            met += 1
    if "min_price" in constraints:
        total += 1
        if price is not None and price >= float(constraints["min_price"]):
            met += 1
    if "max_age" in constraints:
        total += 1
        if age is not None and age <= float(constraints["max_age"]):
            met += 1
    if "min_pieces" in constraints:
        total += 1
        if pieces is not None and pieces >= float(constraints["min_pieces"]):
            met += 1
    if "max_pieces" in constraints:
        total += 1
        if pieces is not None and pieces <= float(constraints["max_pieces"]):
            met += 1
    if "difficulty_any" in constraints:
        total += 1
        allowed = {normalize_text(value) for value in constraints["difficulty_any"]}
        if difficulty in allowed:
            met += 1
    if "age_group_any" in constraints:
        total += 1
        allowed = {normalize_text(value) for value in constraints["age_group_any"]}
        if age_group in allowed:
            met += 1

    return met, total


def compute_proxy_relevance(profile: dict[str, Any], item: dict[str, Any]) -> int:
    text = build_candidate_text(item)
    required_terms = profile.get("required_any", [])
    strong_terms = profile.get("strong_any", [])
    positive_terms = profile.get("positive_any", [])

    required_met = not required_terms or any(contains_phrase(text, term) for term in required_terms)
    strong_hits = sum(1 for term in strong_terms if contains_phrase(text, term))
    positive_hits = sum(1 for term in positive_terms if contains_phrase(text, term))
    constraints_met, constraints_total = constraint_summary(profile, item)

    points = 0.0
    if required_terms:
        points += 1.4 if required_met else -1.4
    points += min(1.8, strong_hits * 0.9)
    points += min(1.0, positive_hits * 0.35)

    if constraints_total:
        constraint_ratio = constraints_met / constraints_total
        points += 1.2 * constraint_ratio
        if constraints_met == 0:
            points -= 0.5
    elif not required_terms and strong_hits:
        # For broad concept queries, one strong catalog match can be enough.
        points += 0.9

    if points >= 1.8:
        return 2
    if points >= 0.8:
        return 1
    return 0


def load_manual_labels(paths: list[Path]) -> dict[tuple[str, str], float]:
    labels: dict[tuple[str, str], float] = {}
    for path in paths:
        if not path.exists():
            continue
        with path.open("r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for row in reader:
                relevance = str(row.get("manual_relevance", "")).strip()
                query_id = str(row.get("query_id", "")).strip()
                set_id = str(row.get("set_id", "")).strip()
                if not relevance or not query_id or not set_id:
                    continue
                try:
                    labels[(query_id, set_id)] = float(relevance)
                except ValueError:
                    continue
    return labels


def default_manual_label_paths(output_dir: Path) -> list[Path]:
    if not output_dir.exists():
        return []
    return sorted(output_dir.glob("manual_eval_*.csv"))


def relevance_for_row(
    query_spec: dict[str, Any],
    item: dict[str, Any],
    product_metadata: dict[str, dict[str, Any]],
    manual_labels: dict[tuple[str, str], float],
) -> tuple[int | float, int, str]:
    merged_item = merge_item_metadata(item, product_metadata)
    proxy_relevance = compute_proxy_relevance(QUERY_PROFILES[query_spec["id"]], merged_item)
    manual_key = (query_spec["id"], str(item.get("set_id")))
    if manual_key in manual_labels:
        return manual_labels[manual_key], proxy_relevance, "manual"
    return proxy_relevance, proxy_relevance, "proxy"


def result_to_detail_row(
    query_spec: dict[str, Any],
    rank: int,
    item: dict[str, Any],
    mode: str,
    product_metadata: dict[str, dict[str, Any]],
    manual_labels: dict[tuple[str, str], float],
    weight_id: str = "",
    weights: dict[str, float] | None = None,
) -> dict[str, Any]:
    profile = QUERY_PROFILES[query_spec["id"]]
    used_relevance, proxy_relevance, relevance_source = relevance_for_row(
        query_spec,
        item,
        product_metadata=product_metadata,
        manual_labels=manual_labels,
    )
    weights = weights or {}
    return {
        "query_id": query_spec["id"],
        "language": query_spec["language"],
        "query": query_spec["query"],
        "intent_tags": ",".join(profile["tags"]),
        "expected_intent": query_spec["expected_intent"],
        "retrieval_mode": mode,
        "weight_id": weight_id,
        "tfidf_weight": weights.get("tfidf", ""),
        "dense_weight": weights.get("dense", ""),
        "metadata_weight": weights.get("metadata", ""),
        "rank": rank,
        "set_id": item.get("set_id"),
        "name": item.get("name"),
        "theme": item.get("theme"),
        "subtheme": item.get("subtheme"),
        "us_retail_price": item.get("us_retail_price"),
        "agerange_min": item.get("agerange_min"),
        "pieces": item.get("pieces"),
        "score": item.get("score"),
        "final_score": item.get("final_score"),
        "tfidf_score": item.get("tfidf_score"),
        "dense_score": item.get("dense_score"),
        "metadata_bonus": item.get("metadata_bonus"),
        "display_bonus": item.get("display_bonus"),
        "proxy_relevance": proxy_relevance,
        "manual_relevance": used_relevance if relevance_source == "manual" else "",
        "used_relevance": used_relevance,
        "relevance_source": relevance_source,
    }


def run_retrieval_mode(
    mode: str,
    top_k: int,
    product_metadata: dict[str, dict[str, Any]],
    manual_labels: dict[tuple[str, str], float],
) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for query_spec in DEFAULT_QUERIES:
        response = recommend_from_text(query_spec["query"], top_k=top_k, retrieval_mode=mode)
        for rank, item in enumerate(response.get("results", []), start=1):
            rows.append(
                result_to_detail_row(
                    query_spec,
                    rank,
                    item,
                    mode=mode,
                    product_metadata=product_metadata,
                    manual_labels=manual_labels,
                )
            )
    return rows


def weight_id(weights: dict[str, float]) -> str:
    return f"t{weights['tfidf']:.2f}_d{weights['dense']:.2f}_m{weights['metadata']:.2f}"


def run_hybrid_weight_grid(
    top_k: int,
    product_metadata: dict[str, dict[str, Any]],
    manual_labels: dict[tuple[str, str], float],
    weight_grid: list[dict[str, float]],
) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    engine = TextRetrievalEngine.from_catalog(retrieval_mode="hybrid")

    for weights in weight_grid:
        engine.score_weights = weights
        current_weight_id = weight_id(weights)
        for query_spec in DEFAULT_QUERIES:
            response = recommend_from_text(
                query_spec["query"],
                top_k=top_k,
                retrieval_mode="hybrid",
                engine=engine,
            )
            for rank, item in enumerate(response.get("results", []), start=1):
                rows.append(
                    result_to_detail_row(
                        query_spec,
                        rank,
                        item,
                        mode="hybrid_tuned",
                        product_metadata=product_metadata,
                        manual_labels=manual_labels,
                        weight_id=current_weight_id,
                        weights=weights,
                    )
                )
    return rows


def recompute_relevance_columns(
    details_df: pd.DataFrame,
    product_metadata: dict[str, dict[str, Any]],
    manual_labels: dict[tuple[str, str], float],
) -> pd.DataFrame:
    query_specs = {query_spec["id"]: query_spec for query_spec in DEFAULT_QUERIES}
    recomputed_rows: list[dict[str, Any]] = []

    for row in details_df.to_dict(orient="records"):
        query_spec = query_specs[str(row["query_id"])]
        item = {
            "set_id": row.get("set_id"),
            "name": row.get("name"),
            "theme": row.get("theme"),
            "subtheme": row.get("subtheme"),
            "us_retail_price": row.get("us_retail_price"),
            "agerange_min": row.get("agerange_min"),
            "pieces": row.get("pieces"),
        }
        used_relevance, proxy_relevance, relevance_source = relevance_for_row(
            query_spec,
            item,
            product_metadata=product_metadata,
            manual_labels=manual_labels,
        )
        row["proxy_relevance"] = proxy_relevance
        row["manual_relevance"] = used_relevance if relevance_source == "manual" else ""
        row["used_relevance"] = used_relevance
        row["relevance_source"] = relevance_source
        recomputed_rows.append(row)

    return pd.DataFrame(recomputed_rows)


def compute_query_metrics(details_df: pd.DataFrame, group_columns: list[str]) -> pd.DataFrame:
    metric_rows: list[dict[str, Any]] = []
    for group_values, group in details_df.groupby(group_columns + ["query_id"], dropna=False):
        if not isinstance(group_values, tuple):
            group_values = (group_values,)

        group = group.sort_values("rank")
        relevances = pd.to_numeric(group["used_relevance"], errors="coerce").fillna(0)
        top3 = relevances[group["rank"] <= 3]
        top10 = relevances[group["rank"] <= 10]
        themes = group["theme"].fillna("").astype(str)
        subthemes = group["subtheme"].fillna("").astype(str)

        row = {column: value for column, value in zip(group_columns + ["query_id"], group_values)}
        query_info = group.iloc[0]
        row.update(
            {
                "query": query_info["query"],
                "intent_tags": query_info["intent_tags"],
                "top1_useful": float(relevances.iloc[0] >= 2) if len(relevances) else 0.0,
                "top3_useful": float((top3 >= 2).any()) if len(top3) else 0.0,
                "top10_acceptable": float((top10 >= 1).any()) if len(top10) else 0.0,
                "precision_at_3": float((top3 >= 2).mean()) if len(top3) else 0.0,
                "precision_at_10": float((top10 >= 1).mean()) if len(top10) else 0.0,
                "avg_relevance": float(relevances.mean()) if len(relevances) else 0.0,
                "distinct_themes_top10": int(themes[themes != ""].nunique()),
                "distinct_subthemes_top10": int(subthemes[subthemes != ""].nunique()),
                "variety_top10": float(
                    min(
                        1.0,
                        (
                            themes[themes != ""].nunique()
                            + subthemes[subthemes != ""].nunique()
                        )
                        / max(1, 2 * min(10, len(group))),
                    )
                ),
                "manual_coverage": float((group["relevance_source"] == "manual").mean()),
            }
        )
        metric_rows.append(row)
    return pd.DataFrame(metric_rows)


def aggregate_metrics(query_metrics_df: pd.DataFrame, group_columns: list[str]) -> pd.DataFrame:
    metric_columns = [
        "top1_useful",
        "top3_useful",
        "top10_acceptable",
        "precision_at_3",
        "precision_at_10",
        "avg_relevance",
        "variety_top10",
        "manual_coverage",
    ]
    summary_df = query_metrics_df.groupby(group_columns, dropna=False)[metric_columns].mean().reset_index()
    summary_df["selection_score"] = (
        summary_df["top1_useful"] * 0.30
        + summary_df["top3_useful"] * 0.25
        + summary_df["top10_acceptable"] * 0.15
        + (summary_df["avg_relevance"] / 2.0) * 0.20
        + summary_df["variety_top10"] * 0.10
    )
    return summary_df.sort_values("selection_score", ascending=False).reset_index(drop=True)


def aggregate_by_intent_tag(query_metrics_df: pd.DataFrame, group_columns: list[str]) -> pd.DataFrame:
    exploded = query_metrics_df.copy()
    exploded["intent_tag"] = exploded["intent_tags"].str.split(",")
    exploded = exploded.explode("intent_tag")
    return aggregate_metrics(exploded, group_columns + ["intent_tag"])


def dataframe_to_markdown(df: pd.DataFrame, max_rows: int | None = None) -> str:
    if df.empty:
        return "_No rows._"

    display_df = df.head(max_rows).copy() if max_rows is not None else df.copy()
    columns = list(display_df.columns)
    lines = [
        "| " + " | ".join(columns) + " |",
        "| " + " | ".join("---" for _ in columns) + " |",
    ]
    for record in display_df.to_dict(orient="records"):
        values = []
        for column in columns:
            value = record.get(column, "")
            if isinstance(value, float):
                value = f"{value:.4f}"
            values.append(str(value).replace("|", "\\|"))
        lines.append("| " + " | ".join(values) + " |")
    return "\n".join(lines)


def write_markdown_report(
    output_path: Path,
    mode_summary: pd.DataFrame,
    tag_summary: pd.DataFrame,
    tuning_summary: pd.DataFrame | None,
    manual_label_count: int,
) -> None:
    lines = [
        "# Retrieval Mode Comparison",
        "",
        f"Manual labels loaded: {manual_label_count}",
        "",
        "If manual labels are missing, metrics use the deterministic proxy relevance in this script.",
        "",
        "## Mode Summary",
        "",
        dataframe_to_markdown(mode_summary),
        "",
        "## By Intent Tag",
        "",
        dataframe_to_markdown(tag_summary),
        "",
    ]

    if tuning_summary is not None and not tuning_summary.empty:
        lines.extend(
            [
                "## Hybrid Weight Tuning",
                "",
                dataframe_to_markdown(tuning_summary, max_rows=10),
                "",
                "Recommended hybrid weights are the first row by `selection_score`.",
                "",
            ]
        )

    output_path.write_text("\n".join(lines), encoding="utf-8")


def parse_weights(raw_weights: list[str] | None) -> list[dict[str, float]]:
    if not raw_weights:
        return DEFAULT_WEIGHT_GRID

    parsed_weights: list[dict[str, float]] = []
    for raw in raw_weights:
        parts = [float(part.strip()) for part in raw.split(",")]
        if len(parts) != 3:
            raise ValueError("--weights must use 'tfidf,dense,metadata'.")
        total = sum(parts)
        if total <= 0:
            raise ValueError("--weights must sum to a positive value.")
        parsed_weights.append(
            {
                "tfidf": round(parts[0] / total, 4),
                "dense": round(parts[1] / total, 4),
                "metadata": round(parts[2] / total, 4),
            }
        )
    return parsed_weights


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Compare and tune LEGO recommender retrieval modes.")
    parser.add_argument("--top-k", type=int, default=10)
    parser.add_argument(
        "--products-path",
        type=Path,
        default=None,
        help="Optional CSV metadata override. By default metadata is read from the products DB.",
    )
    parser.add_argument("--output-dir", type=Path, default=PROJECT_ROOT / "archive" / "evaluation")
    parser.add_argument(
        "--manual-labels",
        type=Path,
        action="append",
        default=None,
        help="CSV files with query_id, set_id and manual_relevance columns. Can be repeated.",
    )
    parser.add_argument("--skip-tuning", action="store_true")
    parser.add_argument(
        "--from-existing-details",
        action="store_true",
        help="Recompute relevance metrics from existing detail CSV files without rerunning retrieval.",
    )
    parser.add_argument(
        "--weights",
        action="append",
        default=None,
        help="Hybrid weights as tfidf,dense,metadata. Can be repeated. Values are normalized.",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)

    manual_paths = args.manual_labels or default_manual_label_paths(args.output_dir)
    manual_labels = load_manual_labels(manual_paths)
    product_metadata = load_product_metadata(args.products_path)

    if args.from_existing_details:
        details_df = pd.read_csv(args.output_dir / "retrieval_comparison_details.csv")
        details_df = recompute_relevance_columns(
            details_df,
            product_metadata=product_metadata,
            manual_labels=manual_labels,
        )
    else:
        comparison_rows: list[dict[str, Any]] = []
        for mode in RETRIEVAL_MODES:
            comparison_rows.extend(
                run_retrieval_mode(
                    mode=mode,
                    top_k=args.top_k,
                    product_metadata=product_metadata,
                    manual_labels=manual_labels,
                )
            )
        details_df = pd.DataFrame(comparison_rows)

    query_metrics_df = compute_query_metrics(details_df, ["retrieval_mode"])
    mode_summary_df = aggregate_metrics(query_metrics_df, ["retrieval_mode"])
    tag_summary_df = aggregate_by_intent_tag(query_metrics_df, ["retrieval_mode"])

    details_df.to_csv(args.output_dir / "retrieval_comparison_details.csv", index=False)
    query_metrics_df.to_csv(args.output_dir / "retrieval_comparison_query_metrics.csv", index=False)
    mode_summary_df.to_csv(args.output_dir / "retrieval_comparison_summary.csv", index=False)
    tag_summary_df.to_csv(args.output_dir / "retrieval_comparison_by_intent.csv", index=False)

    tuning_summary_df: pd.DataFrame | None = None
    if not args.skip_tuning:
        if args.from_existing_details:
            tuning_details_df = pd.read_csv(args.output_dir / "hybrid_tuning_details.csv")
            tuning_details_df = recompute_relevance_columns(
                tuning_details_df,
                product_metadata=product_metadata,
                manual_labels=manual_labels,
            )
        else:
            tuning_rows = run_hybrid_weight_grid(
                top_k=args.top_k,
                product_metadata=product_metadata,
                manual_labels=manual_labels,
                weight_grid=parse_weights(args.weights),
            )
            tuning_details_df = pd.DataFrame(tuning_rows)

        tuning_query_metrics_df = compute_query_metrics(tuning_details_df, ["weight_id"])
        tuning_summary_df = aggregate_metrics(tuning_query_metrics_df, ["weight_id"])
        tuning_weights_df = tuning_details_df[
            ["weight_id", "tfidf_weight", "dense_weight", "metadata_weight"]
        ].drop_duplicates()
        tuning_summary_df = tuning_summary_df.merge(tuning_weights_df, on="weight_id", how="left")
        tuning_summary_df = tuning_summary_df.sort_values("selection_score", ascending=False).reset_index(drop=True)

        tuning_details_df.to_csv(args.output_dir / "hybrid_tuning_details.csv", index=False)
        tuning_query_metrics_df.to_csv(args.output_dir / "hybrid_tuning_query_metrics.csv", index=False)
        tuning_summary_df.to_csv(args.output_dir / "hybrid_tuning_summary.csv", index=False)

    write_markdown_report(
        args.output_dir / "retrieval_comparison_report.md",
        mode_summary=mode_summary_df,
        tag_summary=tag_summary_df,
        tuning_summary=tuning_summary_df,
        manual_label_count=len(manual_labels),
    )

    print(f"Comparison summary: {args.output_dir / 'retrieval_comparison_summary.csv'}")
    print(f"Comparison report: {args.output_dir / 'retrieval_comparison_report.md'}")
    if tuning_summary_df is not None and not tuning_summary_df.empty:
        print(f"Hybrid tuning summary: {args.output_dir / 'hybrid_tuning_summary.csv'}")
        print("Recommended hybrid weights:")
        print(json.dumps(tuning_summary_df.iloc[0].to_dict(), indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
