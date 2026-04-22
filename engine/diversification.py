from __future__ import annotations

from collections import Counter
from typing import Any


def normalize_label(value: Any) -> str:
    if value is None:
        return ""
    text = str(value).strip().lower()
    if text in {"", "unknown", "none", "nan", "<na>"}:
        return ""
    return text


def diversify_results(
    results: list[dict[str, Any]],
    top_k: int = 10,
    subtheme_penalty: float = 0.12,
    theme_penalty: float = 0.05,
    soft_subtheme_limit: int = 2,
) -> list[dict[str, Any]]:
    if top_k <= 0 or not results:
        return []

    ranked_candidates: list[dict[str, Any]] = []
    for index, item in enumerate(results):
        candidate = dict(item)
        candidate["_original_rank"] = index
        candidate["_normalized_theme"] = normalize_label(candidate.get("theme"))
        candidate["_normalized_subtheme"] = normalize_label(candidate.get("subtheme"))
        ranked_candidates.append(candidate)

    unique_themes = {item["_normalized_theme"] for item in ranked_candidates if item["_normalized_theme"]}
    unique_subthemes = {item["_normalized_subtheme"] for item in ranked_candidates if item["_normalized_subtheme"]}
    use_theme_penalty = len(unique_themes) > 1
    use_subtheme_penalty = len(unique_subthemes) > 1

    selected: list[dict[str, Any]] = []
    selected_theme_counts: Counter[str] = Counter()
    selected_subtheme_counts: Counter[str] = Counter()
    remaining = ranked_candidates.copy()

    while remaining and len(selected) < top_k:
        best_index = 0
        best_adjusted_score = float("-inf")
        best_original_score = float("-inf")

        for index, candidate in enumerate(remaining):
            original_score = float(candidate.get("score") or 0.0)
            adjusted_score = original_score

            subtheme = candidate["_normalized_subtheme"]
            if use_subtheme_penalty and subtheme:
                adjusted_score -= subtheme_penalty * selected_subtheme_counts[subtheme]
                if selected_subtheme_counts[subtheme] >= soft_subtheme_limit:
                    adjusted_score -= subtheme_penalty

            theme = candidate["_normalized_theme"]
            if use_theme_penalty and theme:
                adjusted_score -= theme_penalty * selected_theme_counts[theme]

            if adjusted_score > best_adjusted_score:
                best_index = index
                best_adjusted_score = adjusted_score
                best_original_score = original_score
                continue

            if adjusted_score == best_adjusted_score:
                if original_score > best_original_score:
                    best_index = index
                    best_original_score = original_score
                    continue
                if (
                    original_score == best_original_score
                    and candidate["_original_rank"] < remaining[best_index]["_original_rank"]
                ):
                    best_index = index

        selected_candidate = remaining.pop(best_index)
        theme = selected_candidate["_normalized_theme"]
        subtheme = selected_candidate["_normalized_subtheme"]

        if theme:
            selected_theme_counts[theme] += 1
        if subtheme:
            selected_subtheme_counts[subtheme] += 1

        selected_candidate.pop("_original_rank", None)
        selected_candidate.pop("_normalized_theme", None)
        selected_candidate.pop("_normalized_subtheme", None)
        selected.append(selected_candidate)

    return selected
