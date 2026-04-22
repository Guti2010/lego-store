from __future__ import annotations

import argparse
import json
from typing import Any

try:
    from .recommendation_service import recommend_from_text
except ImportError:
    from recommendation_service import recommend_from_text


def format_price(value: Any) -> str | None:
    if value is None:
        return None
    if isinstance(value, (int, float)) and value > 0:
        return f"${value:.2f}"
    return None


def format_age(value: Any) -> str | None:
    if value is None:
        return None
    if isinstance(value, (int, float)):
        return f"recomendado desde los {int(value)} anos"
    return None


def format_pieces(value: Any) -> str | None:
    if value is None:
        return None
    if isinstance(value, (int, float)) and value > 0:
        pieces = int(value)
        return f"{pieces} piezas"
    return None


def humanize_age_group(value: str) -> str:
    mapping = {
        "child": "ninos",
        "teen": "adolescentes",
        "adult": "adultos",
    }
    return mapping.get(value, value)


def build_filters_text(applied_filters: dict[str, Any]) -> str:
    if not applied_filters:
        return "No se aplicaron filtros estructurados fuertes; el ranking se baso principalmente en relevancia textual."

    parts: list[str] = []

    if "theme" in applied_filters:
        parts.append(f"tema '{applied_filters['theme']}'")
    if "difficulty" in applied_filters:
        parts.append(f"dificultad '{applied_filters['difficulty']}'")
    if "age_group_label" in applied_filters:
        parts.append(f"grupo de edad '{humanize_age_group(str(applied_filters['age_group_label']))}'")
    if "max_agerange_min" in applied_filters:
        parts.append(f"edad minima recomendada hasta {applied_filters['max_agerange_min']} anos")
    if "min_us_retail_price" in applied_filters:
        parts.append(f"precio desde ${applied_filters['min_us_retail_price']:.2f}")
    if "max_us_retail_price" in applied_filters:
        parts.append(f"precio hasta ${applied_filters['max_us_retail_price']:.2f}")
    if "min_pieces" in applied_filters:
        parts.append(f"al menos {applied_filters['min_pieces']} piezas")
    if "max_pieces" in applied_filters:
        parts.append(f"hasta {applied_filters['max_pieces']} piezas")

    if not parts:
        return "No se aplicaron filtros estructurados fuertes; el ranking se baso principalmente en relevancia textual."

    return "Filtros aplicados: " + ", ".join(parts) + "."


def build_summary(recommendation_response: dict[str, Any]) -> str:
    results = recommendation_response.get("results", [])
    parsed_intent = recommendation_response.get("parsed_intent", {})
    clean_query = parsed_intent.get("clean_query", "")
    applied_filters = recommendation_response.get("applied_filters", {})

    if not results:
        if applied_filters:
            return (
                "No encontre sets que cumplan esa solicitud con los filtros actuales. "
                "Conviene relajar restricciones de precio, edad o tamano."
            )
        return (
            "No encontre coincidencias claras para esa solicitud. "
            "Prueba mencionar un tema, presupuesto, edad o tipo de set."
        )

    if applied_filters:
        return (
            f"Encontre {len(results)} sets relevantes usando la consulta limpia '{clean_query}' "
            "y los filtros inferidos desde tu solicitud."
        )

    return f"Encontre {len(results)} sets relevantes usando el significado textual de tu solicitud '{clean_query}'."


def build_item_text(item: dict[str, Any]) -> str:
    name = item.get("name", "Unknown set")
    theme = item.get("theme") or "tema desconocido"
    subtheme = item.get("subtheme")
    reason = item.get("reason") or "Es relevante para tu solicitud."

    description_parts = [name]
    if subtheme and str(subtheme).lower() not in {"unknown", ""}:
        description_parts.append(f"es un set de {theme} / {subtheme}")
    else:
        description_parts.append(f"es un set de {theme}")

    attributes: list[str] = []
    price_text = format_price(item.get("us_retail_price"))
    age_text = format_age(item.get("agerange_min"))
    pieces_text = format_pieces(item.get("pieces"))

    if price_text:
        attributes.append(f"con precio de {price_text}")
    if age_text:
        attributes.append(age_text)
    if pieces_text:
        attributes.append(f"con {pieces_text}")

    sentence = " ".join(description_parts)
    if attributes:
        sentence += ", " + ", ".join(attributes)
    sentence += f". Motivo: {reason}"
    return sentence


def format_chatbot_response(recommendation_response: dict[str, Any]) -> dict[str, Any]:
    applied_filters = recommendation_response.get("applied_filters", {})
    results = recommendation_response.get("results", [])

    formatted_items = []
    for item in results:
        formatted_items.append(
            {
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
                "image_url": item.get("image_url"),
                "text": build_item_text(item),
            }
        )

    return {
        "summary": build_summary(recommendation_response),
        "applied_filters_text": build_filters_text(applied_filters),
        "items": formatted_items,
    }


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Format recommendation results into chatbot-friendly text.")
    parser.add_argument("--query", required=True, help="Natural-language user query.")
    parser.add_argument("--top-k", type=int, default=10, help="Number of recommendations to format.")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    recommendation_response = recommend_from_text(args.query, top_k=args.top_k)
    formatted_response = format_chatbot_response(recommendation_response)
    print(json.dumps(formatted_response, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
