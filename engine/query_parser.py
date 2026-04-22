from __future__ import annotations

import argparse
import json
import re
from dataclasses import asdict, dataclass, field

try:
    from .text_retrieval import SearchFilters, TextRetrievalEngine, normalize_query, normalize_text
except ImportError:
    from text_retrieval import SearchFilters, TextRetrievalEngine, normalize_query, normalize_text


THEME_RULES = [
    (r"\bstar wars\b", "Star Wars"),
    (r"\btechnic\b", "Technic"),
    (r"\bcity\b", "City"),
    (r"\bfriends\b", "Friends"),
    (r"\bcreator\b", "Creator"),
    (r"\barchitecture\b", "Architecture"),
    (r"\bideas\b", "Ideas"),
    (r"\bicons\b", "Icons"),
    (r"\bduplo\b", "Duplo"),
    (r"\bninjago\b", "Ninjago"),
    (r"\bharry potter\b", "Harry Potter"),
    (r"\bmarvel\b", "Marvel Super Heroes"),
    (r"\bdisney\b", "Disney"),
    (r"\btrains?\b", "Trains"),
]

SEMANTIC_ALIASES = [
    (r"\bcarros\b", "cars"),
    (r"\bcarro\b", "car"),
    (r"\bcoches\b", "cars"),
    (r"\bcoche\b", "car"),
    (r"\bautos\b", "cars"),
    (r"\bauto\b", "car"),
    (r"\bnaves\b", "spaceship"),
    (r"\bnave\b", "spaceship"),
    (r"\bespacial(?:es)?\b", "space"),
    (r"\baviones\b", "planes"),
    (r"\bavion\b", "plane"),
    (r"\bcamiones\b", "trucks"),
    (r"\bcamion\b", "truck"),
    (r"\bflowers\b", "flower flowers botanical bouquet"),
    (r"\bdecoration\b", "display decoration"),
    (r"\bdecorative\b", "display decorative"),
    (r"\bflores\b", "flower flowers botanical bouquet"),
    (r"\bflor\b", "flower"),
    (r"\bdecorar\b", "display decoration decorative"),
    (r"\bdecoracion\b", "display decoration"),
    (r"\bdecorativo\b", "display decorative"),
    (r"\bdecorativa\b", "display decorative"),
    (r"\bcoleccionistas\b", "collectors collector collectible"),
    (r"\bcoleccionista\b", "collector collectible"),
    (r"\bexhibicion\b", "display showpiece"),
]

STOPWORDS = {
    "a",
    "algo",
    "algun",
    "alguna",
    "algunas",
    "algunos",
    "busco",
    "con",
    "construir",
    "de",
    "del",
    "el",
    "en",
    "for",
    "i",
    "la",
    "las",
    "lego",
    "los",
    "looking",
    "me",
    "necesito",
    "para",
    "por",
    "quiero",
    "set",
    "sets",
    "something",
    "un",
    "una",
    "uno",
    "unos",
    "want",
    "build",
    "building",
    "with",
}


@dataclass
class ParsedIntent:
    original_query: str
    normalized_query: str
    clean_query: str
    filters: SearchFilters
    notes: list[str] = field(default_factory=list)

    def filters_as_dict(self) -> dict[str, object]:
        return {key: value for key, value in asdict(self.filters).items() if value is not None}

    def to_dict(self) -> dict[str, object]:
        return {
            "original_query": self.original_query,
            "normalized_query": self.normalized_query,
            "clean_query": self.clean_query,
            "filters": self.filters_as_dict(),
            "notes": self.notes,
        }


def apply_semantic_aliases(text: str) -> str:
    aliased_text = text
    for pattern, replacement in SEMANTIC_ALIASES:
        aliased_text = re.sub(pattern, replacement, aliased_text)
    return aliased_text


def remove_pattern(text: str, pattern: str) -> str:
    return re.sub(pattern, " ", text)


def tighten_max(current_value: int | float | None, new_value: int | float) -> int | float:
    if current_value is None:
        return new_value
    return min(current_value, new_value)


def tighten_min(current_value: int | float | None, new_value: int | float) -> int | float:
    if current_value is None:
        return new_value
    return max(current_value, new_value)


def extract_theme(text: str, filters: SearchFilters, notes: list[str]) -> None:
    for pattern, theme in THEME_RULES:
        if re.search(pattern, text):
            filters.theme = theme
            notes.append(f"Theme inferred from query terms -> theme='{theme}'.")
            return


def extract_age_signals(text: str, filters: SearchFilters, notes: list[str]) -> str:
    working_text = text

    explicit_age_pattern = re.compile(
        r"\b(?:para|desde)?\s*(\d{1,2})\s*(?:\+|anos?|years?(?:\s+old)?)\b"
    )
    for match in explicit_age_pattern.finditer(working_text):
        age = int(match.group(1))
        if age <= 12:
            filters.max_agerange_min = tighten_max(filters.max_agerange_min, age)
        if age <= 6:
            filters.age_group_label = "child"
        elif age <= 12:
            filters.age_group_label = "teen"
        else:
            filters.age_group_label = "adult"
        notes.append(
            f"Explicit age reference detected -> age_group_label='{filters.age_group_label}'"
            + (
                f", max_agerange_min={filters.max_agerange_min}."
                if filters.max_agerange_min is not None
                else "."
            )
        )
    working_text = explicit_age_pattern.sub(" ", working_text)

    small_child_pattern = r"\b(?:nino|nina|child|kid)(?:s)?\s+(?:pequeno|pequena|small|little)s?\b"
    if re.search(small_child_pattern, working_text):
        filters.age_group_label = filters.age_group_label or "child"
        filters.max_agerange_min = tighten_max(filters.max_agerange_min, 6)
        notes.append("Small-child wording detected -> age_group_label='child', max_agerange_min=6.")
        working_text = remove_pattern(working_text, small_child_pattern)

    child_pattern = r"\b(?:ninos?|ninas?|child(?:ren)?|kids?|infantil(?:es)?|peques?)\b"
    if re.search(child_pattern, working_text) and filters.age_group_label is None:
        filters.age_group_label = "child"
        notes.append("Child-oriented wording detected -> age_group_label='child'.")
        working_text = remove_pattern(working_text, child_pattern)

    teen_pattern = r"\b(?:teen(?:ager)?s?|adolescente(?:s)?|joven(?:es)?)\b"
    if re.search(teen_pattern, working_text) and filters.age_group_label is None:
        filters.age_group_label = "teen"
        notes.append("Teen wording detected -> age_group_label='teen'.")
        working_text = remove_pattern(working_text, teen_pattern)

    adult_pattern = r"\b(?:adults?|adult(?:o|os)?|collector(?:s)?|coleccionista(?:s)?)\b"
    if re.search(adult_pattern, working_text):
        if filters.age_group_label is None:
            filters.age_group_label = "adult"
        notes.append("Adult-oriented wording detected -> age_group_label='adult'.")
        working_text = remove_pattern(working_text, adult_pattern)

    return working_text


def extract_piece_signals(text: str, filters: SearchFilters, notes: list[str]) -> str:
    working_text = text

    between_pattern = re.compile(
        r"\b(?:entre|between)\s*(\d+)\s*(?:y|and|-)\s*(\d+)\s*(?:piezas|pieces)\b"
    )
    for match in between_pattern.finditer(working_text):
        lower_bound = int(match.group(1))
        upper_bound = int(match.group(2))
        filters.min_pieces = tighten_min(filters.min_pieces, min(lower_bound, upper_bound))
        filters.max_pieces = tighten_max(filters.max_pieces, max(lower_bound, upper_bound))
        notes.append(
            f"Piece range detected -> min_pieces={filters.min_pieces}, max_pieces={filters.max_pieces}."
        )
    working_text = between_pattern.sub(" ", working_text)

    max_pattern = re.compile(
        r"\b(?:menos de|hasta|maximo|maximo de|max|under|below)\s*(\d+)\s*(?:piezas|pieces)\b"
    )
    for match in max_pattern.finditer(working_text):
        filters.max_pieces = tighten_max(filters.max_pieces, int(match.group(1)))
        notes.append(f"Upper piece limit detected -> max_pieces={filters.max_pieces}.")
    working_text = max_pattern.sub(" ", working_text)

    min_pattern = re.compile(
        r"\b(?:mas de|al menos|desde|over|above|more than)\s*(\d+)\s*(?:piezas|pieces)\b"
    )
    for match in min_pattern.finditer(working_text):
        filters.min_pieces = tighten_min(filters.min_pieces, int(match.group(1)))
        notes.append(f"Lower piece limit detected -> min_pieces={filters.min_pieces}.")
    working_text = min_pattern.sub(" ", working_text)

    huge_pattern = r"\b(?:enorme|gigante|huge)\b"
    if re.search(huge_pattern, working_text):
        filters.min_pieces = tighten_min(filters.min_pieces, 1500)
        notes.append("Large-size wording detected -> min_pieces=1500.")
        working_text = remove_pattern(working_text, huge_pattern)

    large_pattern = r"\b(?:grande|grandes|big|large|muchas piezas|many pieces|lots of pieces)\b"
    if re.search(large_pattern, working_text):
        filters.min_pieces = tighten_min(filters.min_pieces, 500)
        notes.append("Large-set wording detected -> min_pieces=500.")
        working_text = remove_pattern(working_text, large_pattern)

    small_pattern = r"\b(?:pequeno|pequena|compacto|compacta|small)\b"
    if re.search(small_pattern, working_text):
        filters.max_pieces = tighten_max(filters.max_pieces, 250)
        notes.append("Small-set wording detected -> max_pieces=250.")
        working_text = remove_pattern(working_text, small_pattern)

    return working_text


def extract_difficulty_signals(text: str, filters: SearchFilters, notes: list[str]) -> str:
    working_text = text

    expert_pattern = r"\b(?:expert|experto|experta)\b"
    if re.search(expert_pattern, working_text):
        filters.difficulty = "expert"
        filters.min_pieces = tighten_min(filters.min_pieces, 1500)
        notes.append("Expert wording detected -> difficulty='expert', min_pieces=1500.")
        working_text = remove_pattern(working_text, expert_pattern)

    advanced_pattern = r"\b(?:avanzado|avanzada|advanced|complejo|compleja|complex|dificil|dificiles|difficult|hard|challenging)\b"
    if re.search(advanced_pattern, working_text) and filters.difficulty is None:
        filters.difficulty = "advanced"
        filters.min_pieces = tighten_min(filters.min_pieces, 500)
        notes.append("Advanced wording detected -> difficulty='advanced', min_pieces=500.")
        working_text = remove_pattern(working_text, advanced_pattern)

    intermediate_pattern = r"\b(?:intermedio|intermedia|intermediate)\b"
    if re.search(intermediate_pattern, working_text) and filters.difficulty is None:
        filters.difficulty = "intermediate"
        notes.append("Intermediate wording detected -> difficulty='intermediate'.")
        working_text = remove_pattern(working_text, intermediate_pattern)

    beginner_pattern = r"\b(?:sencillo|sencilla|simple|facil|easy|starter|beginner|principiante)\b"
    if re.search(beginner_pattern, working_text) and filters.difficulty is None:
        filters.difficulty = "beginner"
        filters.max_pieces = tighten_max(filters.max_pieces, 149)
        notes.append("Beginner wording detected -> difficulty='beginner', max_pieces=149.")
        working_text = remove_pattern(working_text, beginner_pattern)

    start_pattern = r"\bpara empezar\b"
    if re.search(start_pattern, working_text):
        if filters.difficulty is None:
            filters.difficulty = "beginner"
        filters.max_pieces = tighten_max(filters.max_pieces, 149)
        notes.append("Start-oriented wording detected -> difficulty='beginner', max_pieces=149.")
        working_text = remove_pattern(working_text, start_pattern)

    return working_text


def extract_price_signals(text: str, filters: SearchFilters, notes: list[str]) -> str:
    working_text = text
    has_price_context = bool(re.search(r"(?:\$|usd|dolares|dollars|precio|presupuesto|budget)", working_text))

    between_pattern = re.compile(
        r"\b(?:entre|between)\s*\$?\s*(\d+(?:\.\d+)?)\s*(?:y|and|-)\s*\$?\s*(\d+(?:\.\d+)?)\b"
    )
    if has_price_context:
        for match in between_pattern.finditer(working_text):
            lower_bound = float(match.group(1))
            upper_bound = float(match.group(2))
            filters.min_us_retail_price = tighten_min(filters.min_us_retail_price, min(lower_bound, upper_bound))
            filters.max_us_retail_price = tighten_max(filters.max_us_retail_price, max(lower_bound, upper_bound))
            notes.append(
                "Price range detected -> "
                + f"min_price={filters.min_us_retail_price}, max_price={filters.max_us_retail_price}."
            )
        working_text = between_pattern.sub(" ", working_text)

    max_pattern = re.compile(r"\b(?:menos de|hasta|maximo|max|under|below)\s*\$?\s*(\d+(?:\.\d+)?)\b")
    if has_price_context:
        for match in max_pattern.finditer(working_text):
            filters.max_us_retail_price = tighten_max(filters.max_us_retail_price, float(match.group(1)))
            notes.append(f"Upper price limit detected -> max_price={filters.max_us_retail_price}.")
        working_text = max_pattern.sub(" ", working_text)

    min_pattern = re.compile(r"\b(?:mas de|desde|over|above|at least)\s*\$?\s*(\d+(?:\.\d+)?)\b")
    if has_price_context:
        for match in min_pattern.finditer(working_text):
            filters.min_us_retail_price = tighten_min(filters.min_us_retail_price, float(match.group(1)))
            notes.append(f"Lower price limit detected -> min_price={filters.min_us_retail_price}.")
        working_text = min_pattern.sub(" ", working_text)

    very_cheap_pattern = r"\b(?:muy barato|super barato|very cheap)\b"
    if re.search(very_cheap_pattern, working_text):
        filters.max_us_retail_price = tighten_max(filters.max_us_retail_price, 35.0)
        notes.append("Very-cheap wording detected -> max_price=35.0.")
        working_text = remove_pattern(working_text, very_cheap_pattern)

    cheap_pattern = r"\b(?:barato|barata|economico|economica|accesible|cheap|budget)\b"
    if re.search(cheap_pattern, working_text):
        filters.max_us_retail_price = tighten_max(filters.max_us_retail_price, 50.0)
        notes.append("Cheap wording detected -> max_price=50.0.")
        working_text = remove_pattern(working_text, cheap_pattern)

    not_expensive_pattern = r"\b(?:no muy caro|no caro|not too expensive|affordable)\b"
    if re.search(not_expensive_pattern, working_text):
        filters.max_us_retail_price = tighten_max(filters.max_us_retail_price, 80.0)
        notes.append("Not-expensive wording detected -> max_price=80.0.")
        working_text = remove_pattern(working_text, not_expensive_pattern)

    expensive_pattern = r"\b(?:caro|cara|premium|expensive|exclusivo|exclusiva)\b"
    if re.search(expensive_pattern, working_text):
        filters.min_us_retail_price = tighten_min(filters.min_us_retail_price, 100.0)
        notes.append("Premium wording detected -> min_price=100.0.")
        working_text = remove_pattern(working_text, expensive_pattern)

    return working_text


def cleanup_query(text: str, filters: SearchFilters) -> str:
    tokens = re.findall(r"[a-z0-9]+", text)
    clean_tokens = [token for token in tokens if token not in STOPWORDS and not token.isdigit()]
    clean_query = " ".join(clean_tokens).strip()

    if clean_query:
        return clean_query
    if filters.theme:
        return normalize_text(filters.theme)
    if filters.difficulty == "beginner" or filters.age_group_label == "child":
        return "starter set"
    if filters.difficulty == "expert":
        return "collector set"
    if filters.difficulty == "advanced" or filters.age_group_label == "adult":
        return "advanced set"
    return "building set"


def parse_user_query(user_query: str) -> ParsedIntent:
    normalized_query = apply_semantic_aliases(normalize_query(user_query))
    filters = SearchFilters()
    notes: list[str] = []

    extract_theme(normalized_query, filters, notes)

    working_query = normalized_query
    working_query = extract_age_signals(working_query, filters, notes)
    working_query = extract_piece_signals(working_query, filters, notes)
    working_query = extract_difficulty_signals(working_query, filters, notes)
    working_query = extract_price_signals(working_query, filters, notes)

    clean_query = cleanup_query(working_query, filters)
    notes.append(f"Clean retrieval query built -> '{clean_query}'.")

    return ParsedIntent(
        original_query=user_query,
        normalized_query=normalized_query,
        clean_query=clean_query,
        filters=filters,
        notes=notes,
    )


def search_from_user_query(user_query: str, top_k: int = 10) -> tuple[ParsedIntent, object]:
    parsed_intent = parse_user_query(user_query)
    engine = TextRetrievalEngine.from_catalog()
    results = engine.search(parsed_intent.clean_query, filters=parsed_intent.filters, top_k=top_k)
    return parsed_intent, results


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Rule-based intent parser for LEGO catalog queries.")
    parser.add_argument("--query", required=True, help="Natural-language user query.")
    parser.add_argument("--run-search", action="store_true", help="Run retrieval after parsing the query.")
    parser.add_argument("--top-k", type=int, default=10, help="Number of results to return when --run-search is used.")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    parsed_intent = parse_user_query(args.query)
    print(json.dumps(parsed_intent.to_dict(), indent=2, ensure_ascii=False))

    if args.run_search:
        engine = TextRetrievalEngine.from_catalog()
        results = engine.search(parsed_intent.clean_query, filters=parsed_intent.filters, top_k=args.top_k)
        print("\nSearch results:")
        if results.empty:
            print("No results matched the parsed intent.")
            return
        print(results.to_string(index=False))


if __name__ == "__main__":
    main()
