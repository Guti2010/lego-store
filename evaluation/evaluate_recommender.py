from __future__ import annotations

import argparse
import csv
import json
import sys
from pathlib import Path
from typing import Any

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from engine.recommendation_service import recommend_from_text


DEFAULT_QUERIES = [
    {
        "id": "q01",
        "language": "es",
        "query": "quiero un technic grande para adulto",
        "expected_intent": "Technic, adulto, muchas piezas",
    },
    {
        "id": "q02",
        "language": "es",
        "query": "algo barato de star wars",
        "expected_intent": "Star Wars economico",
    },
    {
        "id": "q03",
        "language": "es",
        "query": "un set para nino pequeno",
        "expected_intent": "Set infantil o para edad baja",
    },
    {
        "id": "q04",
        "language": "es",
        "query": "algo de carros",
        "expected_intent": "Vehiculos o autos",
    },
    {
        "id": "q05",
        "language": "es",
        "query": "quiero una nave espacial",
        "expected_intent": "Nave, espacio o Star Wars",
    },
    {
        "id": "q06",
        "language": "es",
        "query": "quiero algo dificil para construir",
        "expected_intent": "Set avanzado, experto o muchas piezas",
    },
    {
        "id": "q07",
        "language": "es",
        "query": "lego architecture para adulto",
        "expected_intent": "Architecture adulto",
    },
    {
        "id": "q08",
        "language": "es",
        "query": "castillo grande con muchas piezas",
        "expected_intent": "Castillos grandes o detallados",
    },
    {
        "id": "q09",
        "language": "es",
        "query": "algo de harry potter barato",
        "expected_intent": "Harry Potter economico",
    },
    {
        "id": "q10",
        "language": "es",
        "query": "busco flores para decorar",
        "expected_intent": "Botanicals, flores o display",
    },
    {
        "id": "q11",
        "language": "es",
        "query": "un tren para coleccionista",
        "expected_intent": "Trenes adultos o coleccionables",
    },
    {
        "id": "q12",
        "language": "es",
        "query": "set de dinosaurios para ninos",
        "expected_intent": "Dinosaurios para ninos",
    },
    {
        "id": "q13",
        "language": "es",
        "query": "vehiculo technic no muy caro",
        "expected_intent": "Technic vehiculo precio moderado",
    },
    {
        "id": "q14",
        "language": "es",
        "query": "regalo lego para 5 anos",
        "expected_intent": "Regalo para edad 5",
    },
    {
        "id": "q15",
        "language": "es",
        "query": "ciudad con policias",
        "expected_intent": "City policia",
    },
    {
        "id": "q16",
        "language": "en",
        "query": "big technic car for adults",
        "expected_intent": "Technic adult car",
    },
    {
        "id": "q17",
        "language": "en",
        "query": "cheap star wars set",
        "expected_intent": "Budget Star Wars",
    },
    {
        "id": "q18",
        "language": "en",
        "query": "lego set for small child",
        "expected_intent": "Young child set",
    },
    {
        "id": "q19",
        "language": "en",
        "query": "difficult build with many pieces",
        "expected_intent": "Advanced or expert build",
    },
    {
        "id": "q20",
        "language": "en",
        "query": "spaceship model",
        "expected_intent": "Space or Star Wars ship",
    },
    {
        "id": "q21",
        "language": "en",
        "query": "display set for collectors",
        "expected_intent": "Adult display or collectible model",
    },
    {
        "id": "q22",
        "language": "en",
        "query": "affordable car set",
        "expected_intent": "Budget vehicle or car",
    },
    {
        "id": "q23",
        "language": "en",
        "query": "harry potter castle",
        "expected_intent": "Harry Potter castle",
    },
    {
        "id": "q24",
        "language": "en",
        "query": "train set with minifigures",
        "expected_intent": "Train with minifigures",
    },
    {
        "id": "q25",
        "language": "en",
        "query": "architecture landmark for adults",
        "expected_intent": "Architecture landmark adult",
    },
    {
        "id": "q26",
        "language": "en",
        "query": "beginner lego set",
        "expected_intent": "Beginner or starter set",
    },
    {
        "id": "q27",
        "language": "en",
        "query": "flowers for decoration",
        "expected_intent": "Botanical, floral or decorative display set",
    },
]


def format_value(value: Any) -> str:
    if value is None:
        return ""
    return str(value)


def result_to_row(
    query_spec: dict[str, str],
    rank: int,
    item: dict[str, Any],
    filters: dict[str, Any],
    retrieval_mode: str,
) -> dict[str, Any]:
    return {
        "query_id": query_spec["id"],
        "language": query_spec["language"],
        "query": query_spec["query"],
        "expected_intent": query_spec["expected_intent"],
        "retrieval_mode": retrieval_mode,
        "detected_filters_json": json.dumps(filters, ensure_ascii=False, sort_keys=True),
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
        "semantic_score": item.get("semantic_score"),
        "metadata_bonus": item.get("metadata_bonus"),
        "display_bonus": item.get("display_bonus"),
        "reason": item.get("reason"),
        "manual_relevance": "",
        "manual_notes": "",
    }


def write_csv(rows: list[dict[str, Any]], output_path: Path) -> None:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    fieldnames = list(rows[0].keys()) if rows else []
    with output_path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def write_markdown(
    query_reports: list[dict[str, Any]],
    output_path: Path,
    retrieval_mode: str,
    top_k: int,
) -> None:
    output_path.parent.mkdir(parents=True, exist_ok=True)

    lines = [
        f"# LEGO Recommender Manual Evaluation ({retrieval_mode})",
        "",
        f"Top K: {top_k}",
        "",
        "Use `manual_relevance` in the CSV with a compact scale such as 0=irrelevant, 1=partial, 2=relevant.",
        "",
    ]

    for report in query_reports:
        lines.extend(
            [
                f"## {report['id']} - {report['query']}",
                "",
                f"- Language: {report['language']}",
                f"- Expected intent: {report['expected_intent']}",
                f"- Detected filters: `{json.dumps(report['filters'], ensure_ascii=False, sort_keys=True)}`",
                "",
                "| Rank | Set | Theme | Price | Age | Pieces | Score | Notes |",
                "| --- | --- | --- | --- | --- | --- | --- | --- |",
            ]
        )

        for rank, item in enumerate(report["results"], start=1):
            set_name = format_value(item.get("name")).replace("|", "\\|")
            theme = format_value(item.get("theme")).replace("|", "\\|")
            reason = format_value(item.get("reason")).replace("|", "\\|")
            lines.append(
                "| "
                + " | ".join(
                    [
                        str(rank),
                        set_name,
                        theme,
                        format_value(item.get("us_retail_price")),
                        format_value(item.get("agerange_min")),
                        format_value(item.get("pieces")),
                        format_value(item.get("score")),
                        reason,
                    ]
                )
                + " |"
            )
        lines.append("")

    output_path.write_text("\n".join(lines), encoding="utf-8")


def evaluate(
    retrieval_mode: str,
    top_k: int,
    output_dir: Path,
    output_prefix: str | None = None,
) -> tuple[Path, Path]:
    prefix = output_prefix or f"manual_eval_{retrieval_mode}"
    csv_path = output_dir / f"{prefix}.csv"
    markdown_path = output_dir / f"{prefix}.md"

    rows: list[dict[str, Any]] = []
    query_reports: list[dict[str, Any]] = []

    for query_spec in DEFAULT_QUERIES:
        response = recommend_from_text(
            query_spec["query"],
            top_k=top_k,
            retrieval_mode=retrieval_mode,
        )
        filters = response.get("applied_filters", {})
        results = response.get("results", [])
        query_reports.append(
            {
                **query_spec,
                "filters": filters,
                "results": results,
            }
        )

        for rank, item in enumerate(results, start=1):
            rows.append(result_to_row(query_spec, rank, item, filters, retrieval_mode))

    write_csv(rows, csv_path)
    write_markdown(query_reports, markdown_path, retrieval_mode=retrieval_mode, top_k=top_k)
    return csv_path, markdown_path


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Manual evaluation runner for the LEGO recommender.")
    parser.add_argument(
        "--retrieval-mode",
        choices=["current", "tfidf", "hybrid", "semantic_dense"],
        default="current",
        help="Use current/tfidf for the lexical baseline, hybrid for dense+TF-IDF, or semantic_dense for dense-first retrieval.",
    )
    parser.add_argument("--top-k", type=int, default=10)
    parser.add_argument("--output-dir", type=Path, default=PROJECT_ROOT / "archive" / "evaluation")
    parser.add_argument("--output-prefix", type=str, default=None)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    csv_path, markdown_path = evaluate(
        retrieval_mode=args.retrieval_mode,
        top_k=args.top_k,
        output_dir=args.output_dir,
        output_prefix=args.output_prefix,
    )
    print(f"CSV report: {csv_path}")
    print(f"Markdown report: {markdown_path}")


if __name__ == "__main__":
    main()
