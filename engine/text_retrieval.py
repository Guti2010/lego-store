from __future__ import annotations

import argparse
import re
import unicodedata
from dataclasses import dataclass
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.sparse import hstack
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

try:
    from .catalog_repository import load_catalog_dataframe
    from .semantic_embeddings import (
        build_display_semantic_tags,
        dense_scores_for_products,
        search_with_dense_embeddings,
    )
except ImportError:
    from catalog_repository import load_catalog_dataframe
    from semantic_embeddings import (
        build_display_semantic_tags,
        dense_scores_for_products,
        search_with_dense_embeddings,
    )


PRODUCT_COLUMNS = [
    "set_id",
    "name",
    "theme",
    "subtheme",
    "theme_group",
    "category",
    "pieces",
    "has_valid_pieces",
    "agerange_min",
    "us_retail_price",
    "has_valid_price",
    "image_url",
    "difficulty",
    "age_group_label",
    "description",
]

OUTPUT_COLUMNS = [
    "set_id",
    "name",
    "theme",
    "subtheme",
    "us_retail_price",
    "agerange_min",
    "pieces",
    "image_url",
    "score",
    "final_score",
    "tfidf_score",
    "dense_score",
    "semantic_score",
    "metadata_bonus",
    "display_bonus",
    "reason",
]

DEFAULT_RETRIEVAL_MODE = "hybrid"
RETRIEVAL_MODE_ALIASES = {
    "current": "tfidf",
    "tfidf": "tfidf",
    "hybrid": "hybrid",
    "semantic_dense": "semantic_dense",
}

RETRIEVAL_SCORE_WEIGHTS = {
    "tfidf": {"tfidf": 1.0, "dense": 0.0, "metadata": 1.0},
    "hybrid": {"tfidf": 0.30, "dense": 0.55, "metadata": 0.15},
    "semantic_dense": {"tfidf": 0.0, "dense": 0.85, "metadata": 0.15},
}

HYBRID_DENSE_MIN_CANDIDATES = 400
HYBRID_DENSE_TOP_K_MULTIPLIER = 25

QUERY_ALIASES = {
    "guerra de las galaxias": "star wars",
    "ciudad": "city",
    "amigos": "friends",
    "tecnico": "technic",
    "arquitectura": "architecture",
    "trenes": "trains",
    "tren": "trains",
    "libros": "books",
    "libro": "books",
    "coches": "cars",
    "autos": "cars",
    "vehiculos": "vehicles",
}

AGE_GROUP_EXPANSIONS = {
    "child": "child children kids young play beginner easy starter",
    "teen": "teen teenager youth intermediate play display",
    "adult": "adult adults collector collectible premium display model",
}

DIFFICULTY_EXPANSIONS = {
    "beginner": "beginner starter easy simple small quick",
    "intermediate": "intermediate medium balanced",
    "advanced": "advanced complex difficult challenging detailed",
    "expert": "expert complex difficult challenging collector premium detailed",
}

SEMANTIC_QUERY_EXPANSIONS = [
    (r"\bflowers?\b", "flower flowers floral bouquet botanical plants display"),
    (r"\bdecor(?:ation|ative)?\b", "display model ornamental home decor"),
    (r"\bdisplay\b", "display model showcase collectible shelf decor"),
    (r"\bcollectors?\b", "collector collectible premium adult display showpiece"),
    (r"\bshowpiece\b", "display showcase decorative collector model"),
    (r"\bflores?\b", "flower flowers floral bouquet botanical plants display"),
    (r"\bdecor(?:ar|acion)\b", "display model ornamental home decor"),
    (r"\bcoleccionistas?\b", "collector collectible premium adult display showpiece"),
    (r"\bexhibicion\b", "display showcase showpiece"),
    (r"\bcastillos?\b", "castle medieval fortress knights"),
    (r"\bdinosaurios?\b", "dinosaur dinosaurs jurassic"),
    (r"\bpolicias?\b", "police city station"),
    (r"\bdificil(?:es)?\b", "difficult challenging advanced complex expert"),
    (r"\bcomplicad[oa]s?\b", "difficult challenging advanced complex"),
    (r"\bmuchas piezas\b", "many pieces large detailed"),
    (r"\bcarros?\b", "car cars vehicle vehicles racing"),
    (r"\bcoches?\b", "car cars vehicle vehicles racing"),
    (r"\bnaves?\b", "spaceship spacecraft starship space"),
    (r"\bregalo\b", "gift starter popular"),
]

DISPLAY_INTENT_PATTERN = re.compile(
    r"\b("
    r"display|decor|decoration|decorative|decorar|decoracion|"
    r"collector|collectors|collectible|collectable|coleccionista|coleccionistas|"
    r"showpiece|showcase|exhibit|exhibition|exhibicion"
    r")\b"
)

DISPLAY_QUERY_TERMS = {
    "architecture",
    "art",
    "botanical",
    "bouquet",
    "flower",
    "flowers",
    "floral",
    "flores",
    "icons",
    "landmark",
    "model",
    "skyline",
}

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

DISPLAY_FRIENDLY_SUBTHEME_PATTERN = re.compile(
    r"\b("
    r"architect|botanical|fairground|landmark|landmarks|"
    r"modular buildings collection|sculptures|skylines|"
    r"ultimate collector|winter village"
    r")\b"
)

DISPLAY_FRIENDLY_NAME_PATTERN = re.compile(
    r"\b("
    r"botanical|bouquet|collectable|collectible|collection|collector|collectors|"
    r"decor|display|landmark|sculpture|showpiece"
    r")\b"
)

FLORAL_PATTERN = re.compile(r"\b(botanical|bouquet|floral|flower|flowers)\b")


@dataclass
class SearchFilters:
    max_agerange_min: int | None = None
    age_group_label: str | None = None
    min_us_retail_price: float | None = None
    max_us_retail_price: float | None = None
    min_pieces: int | None = None
    max_pieces: int | None = None
    difficulty: str | None = None
    theme: str | None = None


def resolve_products_path() -> Path:
    script_dir = Path(__file__).resolve().parent
    cwd = Path.cwd().resolve()

    candidates = [
        script_dir.parent / "data" / "products.csv",
        cwd / "data" / "products.csv",
        script_dir / "data" / "processed" / "products.csv",
        cwd / "etl" / "data" / "processed" / "products.csv",
        cwd / "data" / "processed" / "products.csv",
    ]

    for candidate in candidates:
        if candidate.exists():
            return candidate

    searched_paths = "\n".join(str(path) for path in candidates)
    raise FileNotFoundError(
        "No se encontro products.csv. Se revisaron estas rutas:\n"
        f"{searched_paths}"
    )


def normalize_text(value: object) -> str:
    if pd.isna(value):
        return ""

    text = str(value).strip().lower()
    if text in {"", "unknown", "nan", "none", "<na>"}:
        return ""

    text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode("ascii")
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def normalize_query(query: str) -> str:
    normalized_query = normalize_text(query)
    for alias, replacement in QUERY_ALIASES.items():
        normalized_query = normalized_query.replace(alias, replacement)
    return normalized_query


def weighted_field(value: object, repetitions: int) -> str:
    text = normalize_text(value)
    if not text:
        return ""
    return " ".join([text] * repetitions)


def build_text_document(row: pd.Series) -> str:
    parts = [
        weighted_field(row["name"], 3),
        weighted_field(row["theme"], 2),
        weighted_field(row["subtheme"], 2),
        weighted_field(row["theme_group"], 2),
        weighted_field(row["category"], 1),
        normalize_text(row["description"]),
        " ".join(build_display_semantic_tags(row)),
    ]
    return " ".join(part for part in parts if part).strip()


def normalize_retrieval_mode(retrieval_mode: str) -> str:
    try:
        return RETRIEVAL_MODE_ALIASES[retrieval_mode]
    except KeyError as exc:
        valid_modes = ", ".join(RETRIEVAL_MODE_ALIASES)
        raise ValueError(f"retrieval_mode must be one of: {valid_modes}.") from exc


def score_weights_for_mode(retrieval_mode: str) -> dict[str, float]:
    return RETRIEVAL_SCORE_WEIGHTS[normalize_retrieval_mode(retrieval_mode)]


def embeddings_used_for_mode(retrieval_mode: str) -> bool:
    return score_weights_for_mode(retrieval_mode)["dense"] > 0


def expand_semantic_query_text(text: str) -> str:
    expanded_text = text
    for pattern, expansion in SEMANTIC_QUERY_EXPANSIONS:
        if re.search(pattern, expanded_text):
            expanded_text = re.sub(pattern, f" {expansion} ", expanded_text)
    return re.sub(r"\s+", " ", expanded_text).strip()


def is_display_intent(normalized_query: str, filters: SearchFilters | None) -> bool:
    if DISPLAY_INTENT_PATTERN.search(normalized_query):
        return True

    query_terms = set(normalized_query.split())
    has_display_query_term = bool(query_terms.intersection(DISPLAY_QUERY_TERMS))
    is_adult_query = filters is not None and filters.age_group_label == "adult"

    if is_adult_query and has_display_query_term:
        return True
    if {"architecture", "landmark"}.issubset(query_terms):
        return True
    if {"flower", "decoration"}.issubset(query_terms) or {"flowers", "decoration"}.issubset(query_terms):
        return True

    return False


class TextRetrievalEngine:
    def __init__(self, products_df: pd.DataFrame, retrieval_mode: str = DEFAULT_RETRIEVAL_MODE) -> None:
        self.retrieval_mode = normalize_retrieval_mode(retrieval_mode)
        self.score_weights = score_weights_for_mode(self.retrieval_mode)
        self.products_df = products_df.copy()
        self.products_df["text_document"] = self.products_df.apply(build_text_document, axis=1)
        self.products_df["normalized_name"] = self.products_df["name"].apply(normalize_text)
        self.products_df["normalized_theme"] = self.products_df["theme"].apply(normalize_text)
        self.products_df["normalized_subtheme"] = self.products_df["subtheme"].apply(normalize_text)
        self.products_df["normalized_theme_group"] = self.products_df["theme_group"].apply(normalize_text)
        self.products_df["normalized_category"] = self.products_df["category"].apply(normalize_text)
        self.products_df["normalized_difficulty"] = self.products_df["difficulty"].apply(normalize_text)
        self.products_df["normalized_age_group"] = self.products_df["age_group_label"].apply(normalize_text)
        self.products_df["normalized_display_tags"] = self.products_df.apply(
            lambda row: normalize_text(" ".join(build_display_semantic_tags(row))),
            axis=1,
        )
        self.products_df["normalized_primary_text"] = (
            self.products_df["normalized_name"]
            + " "
            + self.products_df["normalized_theme"]
            + " "
            + self.products_df["normalized_subtheme"]
            + " "
            + self.products_df["normalized_theme_group"]
            + " "
            + self.products_df["normalized_display_tags"]
        ).str.strip()

        self.word_vectorizer = TfidfVectorizer(
            analyzer="word",
            ngram_range=(1, 2),
            stop_words="english",
            min_df=2,
            max_df=0.95,
        )
        self.char_vectorizer = TfidfVectorizer(
            analyzer="char_wb",
            ngram_range=(3, 5),
            min_df=2,
        )

        word_matrix = self.word_vectorizer.fit_transform(self.products_df["text_document"])
        char_matrix = self.char_vectorizer.fit_transform(self.products_df["text_document"])
        self.search_matrix = hstack([word_matrix, char_matrix]).tocsr()

    @classmethod
    def from_csv(
        cls,
        products_path: Path | None = None,
        retrieval_mode: str = DEFAULT_RETRIEVAL_MODE,
    ) -> "TextRetrievalEngine":
        resolved_path = products_path or resolve_products_path()
        products_df = pd.read_csv(resolved_path)
        missing_columns = [column for column in PRODUCT_COLUMNS if column not in products_df.columns]
        if missing_columns:
            raise ValueError(
                "products.csv no tiene todas las columnas necesarias para retrieval: "
                + ", ".join(missing_columns)
            )
        return cls(products_df, retrieval_mode=retrieval_mode)

    @classmethod
    def from_catalog(cls, retrieval_mode: str = DEFAULT_RETRIEVAL_MODE) -> "TextRetrievalEngine":
        products_df = load_catalog_dataframe(active_only=True)
        missing_columns = [column for column in PRODUCT_COLUMNS if column not in products_df.columns]
        if missing_columns:
            raise ValueError(
                "La tabla products no tiene todas las columnas necesarias para retrieval: "
                + ", ".join(missing_columns)
            )
        return cls(products_df, retrieval_mode=retrieval_mode)

    def _apply_filters(self, filters: SearchFilters | None) -> pd.Series:
        mask = pd.Series(True, index=self.products_df.index)
        if filters is None:
            return mask

        if filters.max_agerange_min is not None:
            mask &= self.products_df["agerange_min"].notna()
            mask &= self.products_df["agerange_min"] <= filters.max_agerange_min

        if filters.age_group_label is not None:
            mask &= self.products_df["age_group_label"].astype("string").str.lower() == filters.age_group_label.lower()

        if filters.min_us_retail_price is not None:
            mask &= self.products_df["us_retail_price"] >= filters.min_us_retail_price

        if filters.max_us_retail_price is not None:
            mask &= self.products_df["us_retail_price"] > 0
            mask &= self.products_df["us_retail_price"] <= filters.max_us_retail_price

        if filters.min_pieces is not None:
            mask &= self.products_df["pieces"] >= filters.min_pieces

        if filters.max_pieces is not None:
            mask &= self.products_df["pieces"] <= filters.max_pieces

        if filters.difficulty is not None:
            mask &= self.products_df["difficulty"].astype("string").str.lower() == filters.difficulty.lower()

        if filters.theme is not None:
            mask &= self.products_df["theme"].astype("string").str.lower() == filters.theme.lower()

        return mask

    def _build_dense_query(self, normalized_query: str, filters: SearchFilters | None) -> str:
        parts = [expand_semantic_query_text(normalized_query)]

        if filters is not None:
            if filters.theme is not None:
                parts.append(f"Theme: {normalize_text(filters.theme)}")
            if filters.difficulty is not None:
                difficulty = normalize_text(filters.difficulty)
                parts.extend([f"Difficulty: {difficulty}", DIFFICULTY_EXPANSIONS.get(difficulty, "")])
            if filters.age_group_label is not None:
                age_group = normalize_text(filters.age_group_label)
                parts.extend([f"Age group: {age_group}", AGE_GROUP_EXPANSIONS.get(age_group, "")])
            if filters.min_pieces is not None and filters.min_pieces >= 1500:
                parts.append("large huge detailed complex collector many pieces")
            elif filters.min_pieces is not None and filters.min_pieces >= 500:
                parts.append("medium large detailed many pieces")
            if filters.max_pieces is not None and filters.max_pieces <= 250:
                parts.append("small compact starter quick")
            if filters.max_us_retail_price is not None:
                parts.append("cheap budget affordable value")
            if filters.min_us_retail_price is not None:
                parts.append("premium collector large display")

        return " ".join(part for part in parts if part).strip()

    def _dense_scores_for_frame(
        self,
        normalized_query: str,
        filters: SearchFilters | None,
        products_df: pd.DataFrame,
    ) -> np.ndarray:
        if self.score_weights["dense"] <= 0:
            return np.zeros(len(products_df), dtype=float)

        dense_query = self._build_dense_query(normalized_query, filters)
        if not dense_query:
            return np.zeros(len(products_df), dtype=float)

        return dense_scores_for_products(dense_query, products_df)

    def _select_dense_candidates(self, candidate_df: pd.DataFrame, top_k: int) -> pd.DataFrame:
        if self.retrieval_mode != "hybrid":
            return candidate_df

        dense_limit = min(
            len(candidate_df),
            max(top_k * HYBRID_DENSE_TOP_K_MULTIPLIER, HYBRID_DENSE_MIN_CANDIDATES),
        )
        if dense_limit >= len(candidate_df):
            return candidate_df

        preliminary_score = (
            candidate_df["tfidf_score"] * self.score_weights["tfidf"]
            + candidate_df["metadata_bonus"] * self.score_weights["metadata"]
        )
        return (
            candidate_df.assign(_preliminary_score=preliminary_score)
            .sort_values(["_preliminary_score", "has_valid_pieces", "has_valid_price"], ascending=False)
            .head(dense_limit)
            .drop(columns=["_preliminary_score"])
        )

    def search_with_dense_embeddings(self, query: str, top_k: int = 50) -> pd.DataFrame:
        normalized_query = normalize_query(query)
        dense_query = self._build_dense_query(normalized_query, filters=None)
        return search_with_dense_embeddings(dense_query, self.products_df, top_k=top_k)

    def _metadata_bonus(self, candidate_df: pd.DataFrame, normalized_query: str) -> pd.Series:
        query_terms = set(normalized_query.split())
        if not query_terms:
            return pd.Series(0.0, index=candidate_df.index)

        name_match = candidate_df["normalized_name"].apply(lambda value: bool(query_terms.intersection(value.split())))
        theme_match = candidate_df["normalized_theme"].apply(lambda value: bool(query_terms.intersection(value.split())))
        subtheme_match = candidate_df["normalized_subtheme"].apply(lambda value: bool(query_terms.intersection(value.split())))
        theme_group_match = candidate_df["normalized_theme_group"].apply(
            lambda value: bool(query_terms.intersection(value.split()))
        )
        theme_phrase_match = candidate_df["normalized_theme"].apply(
            lambda value: bool(value) and value in normalized_query
        )
        subtheme_phrase_match = candidate_df["normalized_subtheme"].apply(
            lambda value: bool(value) and value in normalized_query
        )
        term_coverage = candidate_df["normalized_primary_text"].apply(
            lambda value: len(query_terms.intersection(value.split())) / len(query_terms)
        )

        return (
            name_match.astype(float) * 0.12
            + theme_match.astype(float) * 0.14
            + subtheme_match.astype(float) * 0.10
            + theme_group_match.astype(float) * 0.06
            + theme_phrase_match.astype(float) * 0.18
            + subtheme_phrase_match.astype(float) * 0.08
            + term_coverage.astype(float) * 0.20
        )

    def _display_bonus(
        self,
        candidate_df: pd.DataFrame,
        normalized_query: str,
        filters: SearchFilters | None,
    ) -> pd.Series:
        if not is_display_intent(normalized_query, filters):
            return pd.Series(0.0, index=candidate_df.index)

        display_text = (
            candidate_df["normalized_name"]
            + " "
            + candidate_df["normalized_subtheme"]
            + " "
            + candidate_df["normalized_display_tags"]
        )
        name_or_subtheme_signal = display_text.apply(lambda value: bool(DISPLAY_FRIENDLY_NAME_PATTERN.search(value)))
        theme_signal = candidate_df["normalized_theme"].isin(DISPLAY_FRIENDLY_THEMES)
        theme_group_signal = candidate_df["normalized_theme_group"].isin(DISPLAY_FRIENDLY_THEME_GROUPS)
        adult_signal = candidate_df["normalized_age_group"] == "adult"
        difficulty_signal = candidate_df["normalized_difficulty"].isin({"advanced", "expert"})
        curated_floral_signal = display_text.apply(lambda value: bool(FLORAL_PATTERN.search(value))) & (
            theme_signal
            | theme_group_signal
            | adult_signal
            | difficulty_signal
            | display_text.str.contains(r"\bdisplay\b", regex=True)
        )
        subtheme_signal = candidate_df["normalized_subtheme"].apply(
            lambda value: bool(DISPLAY_FRIENDLY_SUBTHEME_PATTERN.search(value))
        )
        buildable_signal = candidate_df["normalized_category"].isin({"normal", "collection"})
        piece_signal = candidate_df["pieces"].fillna(0) >= 500

        bonus = (
            name_or_subtheme_signal.astype(float) * 0.16
            + curated_floral_signal.astype(float) * 0.12
            + subtheme_signal.astype(float) * 0.12
            + theme_signal.astype(float) * 0.10
            + theme_group_signal.astype(float) * 0.10
            + adult_signal.astype(float) * 0.10
            + difficulty_signal.astype(float) * 0.07
            + buildable_signal.astype(float) * 0.04
            + piece_signal.astype(float) * 0.04
        )
        return bonus.clip(upper=0.34)

    def _build_reason(self, row: pd.Series, normalized_query: str, filters: SearchFilters | None) -> str:
        reasons: list[str] = []
        query_terms = set(normalized_query.split())

        if query_terms.intersection(row["normalized_name"].split()):
            reasons.append("coincide con terminos del nombre")
        if query_terms.intersection(row["normalized_theme"].split()) or query_terms.intersection(
            row["normalized_subtheme"].split()
        ):
            reasons.append("se alinea con el tema o subtema pedido")
        if query_terms.intersection(row["normalized_theme_group"].split()):
            reasons.append("encaja con el tipo general de set")
        if float(row.get("display_bonus") or 0.0) >= 0.20:
            reasons.append("encaja como pieza de exhibicion o coleccion")

        if filters is not None:
            if filters.max_us_retail_price is not None and row["us_retail_price"] > 0:
                reasons.append("respeta el rango de precio solicitado")
            if filters.max_agerange_min is not None and not pd.isna(row["agerange_min"]):
                reasons.append("se ajusta a la edad indicada")
            if filters.difficulty is not None and str(row["difficulty"]).lower() == filters.difficulty.lower():
                reasons.append("coincide con la dificultad pedida")

        if not reasons:
            reasons.append("alta similitud textual en campos principales del catalogo")

        return reasons[0].capitalize() + "."

    def search(
        self,
        query: str,
        filters: SearchFilters | None = None,
        top_k: int = 10,
    ) -> pd.DataFrame:
        normalized_query = normalize_query(query)
        if not normalized_query:
            raise ValueError("La consulta textual no puede estar vacia.")

        lexical_query = (
            expand_semantic_query_text(normalized_query)
            if is_display_intent(normalized_query, filters)
            else normalized_query
        )
        query_word = self.word_vectorizer.transform([lexical_query])
        query_char = self.char_vectorizer.transform([lexical_query])
        query_vector = hstack([query_word, query_char]).tocsr()

        tfidf_scores = cosine_similarity(query_vector, self.search_matrix).ravel()
        candidate_mask = self._apply_filters(filters)
        if not candidate_mask.any():
            return pd.DataFrame(columns=OUTPUT_COLUMNS)

        candidate_df = self.products_df.loc[candidate_mask].copy()
        candidate_df["tfidf_score"] = tfidf_scores[candidate_mask.to_numpy()]
        candidate_df["display_bonus"] = self._display_bonus(candidate_df, normalized_query, filters)
        candidate_df["metadata_bonus"] = (
            self._metadata_bonus(candidate_df, normalized_query)
            + candidate_df["display_bonus"]
        )
        candidate_df["dense_score"] = 0.0

        if self.score_weights["dense"] > 0:
            dense_candidate_df = self._select_dense_candidates(candidate_df, top_k)
            candidate_df.loc[dense_candidate_df.index, "dense_score"] = self._dense_scores_for_frame(
                normalized_query,
                filters,
                dense_candidate_df,
            )

        weights = self.score_weights
        candidate_df["final_score"] = (
            candidate_df["tfidf_score"] * weights["tfidf"]
            + candidate_df["dense_score"] * weights["dense"]
            + candidate_df["metadata_bonus"] * weights["metadata"]
        )
        candidate_df = candidate_df.sort_values(["final_score", "has_valid_pieces", "has_valid_price"], ascending=False)
        candidate_df = candidate_df.head(top_k).copy()
        candidate_df["final_score"] = candidate_df["final_score"].round(4).astype(float)
        candidate_df["score"] = candidate_df["final_score"]
        candidate_df["tfidf_score"] = candidate_df["tfidf_score"].round(4).astype(float)
        candidate_df["dense_score"] = candidate_df["dense_score"].round(4).astype(float)
        candidate_df["semantic_score"] = candidate_df["dense_score"]
        candidate_df["metadata_bonus"] = candidate_df["metadata_bonus"].round(4).astype(float)
        candidate_df["display_bonus"] = candidate_df["display_bonus"].round(4).astype(float)
        candidate_df["reason"] = candidate_df.apply(
            lambda row: self._build_reason(row, normalized_query, filters),
            axis=1,
        )

        return candidate_df[
            [
                "set_id",
                "name",
                "theme",
                "subtheme",
                "us_retail_price",
                "agerange_min",
                "pieces",
                "image_url",
                "score",
                "final_score",
                "tfidf_score",
                "dense_score",
                "semantic_score",
                "metadata_bonus",
                "display_bonus",
                "reason",
            ]
        ].reset_index(drop=True)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Motor de retrieval textual para el catalogo LEGO.")
    parser.add_argument("--query", required=True, help="Consulta textual del usuario.")
    parser.add_argument("--top-k", type=int, default=10, help="Cantidad de resultados a devolver.")
    parser.add_argument(
        "--retrieval-mode",
        choices=["current", "tfidf", "hybrid", "semantic_dense"],
        default="hybrid",
        help="tfidf keeps the lexical baseline; hybrid mixes TF-IDF and dense embeddings; semantic_dense prioritizes dense embeddings.",
    )
    parser.add_argument("--max-agerange-min", type=int, default=None)
    parser.add_argument("--age-group-label", type=str, default=None)
    parser.add_argument("--min-price", type=float, default=None)
    parser.add_argument("--max-price", type=float, default=None)
    parser.add_argument("--min-pieces", type=int, default=None)
    parser.add_argument("--max-pieces", type=int, default=None)
    parser.add_argument("--difficulty", type=str, default=None)
    parser.add_argument("--theme", type=str, default=None)
    return parser.parse_args()


def build_filters(args: argparse.Namespace) -> SearchFilters:
    return SearchFilters(
        max_agerange_min=args.max_agerange_min,
        age_group_label=args.age_group_label,
        min_us_retail_price=args.min_price,
        max_us_retail_price=args.max_price,
        min_pieces=args.min_pieces,
        max_pieces=args.max_pieces,
        difficulty=args.difficulty,
        theme=args.theme,
    )


def main() -> None:
    args = parse_args()
    engine = TextRetrievalEngine.from_catalog(retrieval_mode=args.retrieval_mode)
    filters = build_filters(args)
    results = engine.search(args.query, filters=filters, top_k=args.top_k)

    print("Estrategia: retrieval configurable con TF-IDF, embeddings densos y filtros estructurados.")
    print(f"Consulta: {args.query}")
    print("\nResultados:")
    if results.empty:
        print("No se encontraron resultados para esa consulta y filtros.")
        return

    print(results.to_string(index=False))


if __name__ == "__main__":
    main()
