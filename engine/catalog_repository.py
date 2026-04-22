from __future__ import annotations

import os
import sqlite3
from pathlib import Path
from typing import Any

import pandas as pd


PRODUCT_COLUMNS = [
    "set_id",
    "name",
    "year",
    "theme",
    "subtheme",
    "theme_group",
    "category",
    "pieces",
    "has_valid_pieces",
    "minifigs",
    "agerange_min",
    "age_group_label",
    "us_retail_price",
    "has_valid_price",
    "image_url",
    "difficulty",
    "stock",
    "available",
    "description",
    "is_active",
    "created_at",
    "updated_at",
]

EDITABLE_PRODUCT_COLUMNS = [
    "name",
    "year",
    "theme",
    "subtheme",
    "theme_group",
    "category",
    "pieces",
    "has_valid_pieces",
    "minifigs",
    "agerange_min",
    "age_group_label",
    "us_retail_price",
    "has_valid_price",
    "image_url",
    "difficulty",
    "stock",
    "available",
    "description",
    "is_active",
]

CSV_OPTIONAL_COLUMNS = ["brickset_url", "thumbnail_url"]

PRODUCT_COLUMN_DEFINITIONS = {
    "set_id": "TEXT PRIMARY KEY",
    "name": "TEXT",
    "year": "INTEGER",
    "theme": "TEXT",
    "subtheme": "TEXT",
    "theme_group": "TEXT",
    "category": "TEXT",
    "pieces": "INTEGER",
    "has_valid_pieces": "INTEGER NOT NULL DEFAULT 0",
    "minifigs": "INTEGER",
    "agerange_min": "REAL",
    "age_group_label": "TEXT",
    "us_retail_price": "REAL",
    "has_valid_price": "INTEGER NOT NULL DEFAULT 0",
    "image_url": "TEXT",
    "difficulty": "TEXT",
    "stock": "INTEGER",
    "available": "INTEGER NOT NULL DEFAULT 1",
    "description": "TEXT",
    "is_active": "INTEGER NOT NULL DEFAULT 1",
    "created_at": "TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP",
    "updated_at": "TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP",
}


def project_root() -> Path:
    return Path(__file__).resolve().parent.parent


def resolve_db_path(db_path: str | Path | None = None) -> Path:
    configured_path = db_path or os.getenv("LEGO_DB_PATH")
    if configured_path:
        return Path(configured_path).expanduser().resolve()
    return (project_root() / "backend" / "storage" / "lego_catalog.db").resolve()


def resolve_csv_path(csv_path: str | Path | None = None) -> Path:
    configured_path = csv_path or os.getenv("LEGO_PRODUCTS_CSV")
    if configured_path:
        return Path(configured_path).expanduser().resolve()
    return (project_root() / "data" / "products.csv").resolve()


def connect(db_path: str | Path | None = None) -> sqlite3.Connection:
    resolved_path = resolve_db_path(db_path)
    resolved_path.parent.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(resolved_path)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")
    return connection


def initialize_database(db_path: str | Path | None = None) -> Path:
    resolved_path = resolve_db_path(db_path)
    column_sql = ",\n            ".join(
        f"{column} {definition}" for column, definition in PRODUCT_COLUMN_DEFINITIONS.items()
    )

    with connect(resolved_path) as connection:
        connection.execute(
            f"""
            CREATE TABLE IF NOT EXISTS products (
                {column_sql}
            )
            """
        )
        connection.execute(
            """
            CREATE INDEX IF NOT EXISTS idx_products_active_theme
            ON products (is_active, theme, subtheme)
            """
        )
        connection.execute(
            """
            CREATE INDEX IF NOT EXISTS idx_products_active_available
            ON products (is_active, available)
            """
        )

    return resolved_path


def count_products(db_path: str | Path | None = None, active_only: bool = False) -> int:
    initialize_database(db_path)
    where_clause = " WHERE is_active = 1" if active_only else ""
    with connect(db_path) as connection:
        row = connection.execute(f"SELECT COUNT(*) AS count FROM products{where_clause}").fetchone()
    return int(row["count"])


def clean_text(value: object) -> str | None:
    if value is None or pd.isna(value):
        return None
    text = str(value).strip()
    if text.lower() in {"", "nan", "none", "<na>"}:
        return None
    return text


def clean_int(value: object) -> int | None:
    if value is None or pd.isna(value) or value == "":
        return None
    try:
        return int(float(value))
    except (TypeError, ValueError):
        return None


def clean_float(value: object) -> float | None:
    if value is None or pd.isna(value) or value == "":
        return None
    try:
        return float(value)
    except (TypeError, ValueError):
        return None


def clean_bool(value: object, default: bool = False) -> int:
    if value is None or pd.isna(value) or value == "":
        return int(default)
    if isinstance(value, bool):
        return int(value)
    if isinstance(value, (int, float)):
        return int(bool(value))

    text = str(value).strip().lower()
    if text in {"true", "1", "yes", "y", "available"}:
        return 1
    if text in {"false", "0", "no", "n", "unavailable"}:
        return 0
    return int(default)


def row_to_product(row: sqlite3.Row | dict[str, Any]) -> dict[str, Any]:
    product = dict(row)
    for column in ["has_valid_pieces", "has_valid_price", "available", "is_active"]:
        if column in product and product[column] is not None:
            product[column] = bool(product[column])
    return product


def normalize_product_payload(payload: dict[str, Any], include_set_id: bool = False) -> dict[str, Any]:
    normalized: dict[str, Any] = {}
    allowed_columns = set(EDITABLE_PRODUCT_COLUMNS)
    if include_set_id:
        allowed_columns.add("set_id")

    for column, value in payload.items():
        if column not in allowed_columns:
            continue

        if column in {"set_id", "name", "theme", "subtheme", "theme_group", "category", "age_group_label", "image_url", "difficulty", "description"}:
            normalized[column] = clean_text(value)
        elif column in {"year", "pieces", "minifigs", "stock"}:
            normalized[column] = clean_int(value)
        elif column in {"agerange_min", "us_retail_price"}:
            normalized[column] = clean_float(value)
        elif column in {"has_valid_pieces", "has_valid_price", "available", "is_active"}:
            normalized[column] = clean_bool(value)
        else:
            normalized[column] = value

    if "has_valid_pieces" in allowed_columns and normalized.get("has_valid_pieces") is None:
        pieces = normalized.get("pieces")
        if pieces is not None:
            normalized["has_valid_pieces"] = int(pieces > 0)
    if "has_valid_price" in allowed_columns and normalized.get("has_valid_price") is None:
        price = normalized.get("us_retail_price")
        if price is not None:
            normalized["has_valid_price"] = int(price > 0)

    return normalized


def product_record_from_row(row: pd.Series) -> dict[str, Any]:
    return {
        "set_id": clean_text(row.get("set_id")),
        "name": clean_text(row.get("name")),
        "year": clean_int(row.get("year")),
        "theme": clean_text(row.get("theme")),
        "subtheme": clean_text(row.get("subtheme")),
        "theme_group": clean_text(row.get("theme_group")),
        "category": clean_text(row.get("category")),
        "pieces": clean_int(row.get("pieces")),
        "has_valid_pieces": clean_bool(row.get("has_valid_pieces")),
        "minifigs": clean_int(row.get("minifigs")),
        "agerange_min": clean_float(row.get("agerange_min")),
        "age_group_label": clean_text(row.get("age_group_label")),
        "us_retail_price": clean_float(row.get("us_retail_price")),
        "has_valid_price": clean_bool(row.get("has_valid_price")),
        "image_url": clean_text(row.get("image_url")),
        "difficulty": clean_text(row.get("difficulty")),
        "stock": clean_int(row.get("stock")),
        "available": clean_bool(row.get("available"), default=True),
        "description": clean_text(row.get("description")),
        "is_active": 1,
    }


def validate_catalog_columns(products_df: pd.DataFrame) -> None:
    required_csv_columns = [column for column in PRODUCT_COLUMNS if column not in {"is_active", "created_at", "updated_at"}]
    missing_columns = [column for column in required_csv_columns if column not in products_df.columns]
    if missing_columns:
        raise ValueError(
            "products.csv no tiene todas las columnas necesarias para migrar: "
            + ", ".join(missing_columns)
        )


def load_products_from_csv(
    csv_path: str | Path | None = None,
    db_path: str | Path | None = None,
    replace_existing: bool = False,
) -> dict[str, Any]:
    resolved_csv_path = resolve_csv_path(csv_path)
    resolved_db_path = initialize_database(db_path)

    if not resolved_csv_path.exists():
        raise FileNotFoundError(f"No se encontro el catalogo CSV en {resolved_csv_path}")

    products_df = pd.read_csv(resolved_csv_path)
    validate_catalog_columns(products_df)
    records = [
        product_record_from_row(row)
        for _, row in products_df.iterrows()
        if clean_text(row.get("set_id"))
    ]

    insert_columns = [
        "set_id",
        "name",
        "year",
        "theme",
        "subtheme",
        "theme_group",
        "category",
        "pieces",
        "has_valid_pieces",
        "minifigs",
        "agerange_min",
        "age_group_label",
        "us_retail_price",
        "has_valid_price",
        "image_url",
        "difficulty",
        "stock",
        "available",
        "description",
        "is_active",
    ]
    placeholders = ", ".join([f":{column}" for column in insert_columns])
    column_sql = ", ".join(insert_columns)

    if replace_existing:
        update_sql = ", ".join(
            f"{column} = excluded.{column}"
            for column in insert_columns
            if column not in {"set_id", "created_at"}
        )
        conflict_sql = f"DO UPDATE SET {update_sql}, updated_at = CURRENT_TIMESTAMP"
    else:
        conflict_sql = "DO NOTHING"

    sql = f"""
        INSERT INTO products ({column_sql})
        VALUES ({placeholders})
        ON CONFLICT(set_id) {conflict_sql}
    """

    before_count = count_products(resolved_db_path)
    with connect(resolved_db_path) as connection:
        connection.executemany(sql, records)
    after_count = count_products(resolved_db_path)

    return {
        "db_path": str(resolved_db_path),
        "csv_path": str(resolved_csv_path),
        "csv_rows": len(products_df),
        "records_processed": len(records),
        "inserted": max(after_count - before_count, 0),
        "total_products": after_count,
        "replace_existing": replace_existing,
    }


def ensure_catalog_database(
    db_path: str | Path | None = None,
    csv_path: str | Path | None = None,
) -> Path:
    resolved_db_path = initialize_database(db_path)
    if count_products(resolved_db_path) == 0:
        load_products_from_csv(csv_path=csv_path, db_path=resolved_db_path)
    return resolved_db_path


def get_active_products(db_path: str | Path | None = None) -> list[dict[str, Any]]:
    products_df = load_catalog_dataframe(active_only=True, db_path=db_path)
    return products_df.to_dict(orient="records")


def load_catalog_dataframe(
    active_only: bool = True,
    db_path: str | Path | None = None,
) -> pd.DataFrame:
    ensure_catalog_database(db_path)
    where_clause = "WHERE is_active = 1" if active_only else ""
    columns_sql = ", ".join(PRODUCT_COLUMNS)
    query = f"SELECT {columns_sql} FROM products {where_clause} ORDER BY set_id"

    with connect(db_path) as connection:
        products_df = pd.read_sql_query(query, connection)

    bool_columns = ["has_valid_pieces", "has_valid_price", "available", "is_active"]
    for column in bool_columns:
        if column in products_df.columns:
            products_df[column] = products_df[column].fillna(0).astype(bool)

    return products_df


def refresh_catalog_source(db_path: str | Path | None = None) -> pd.DataFrame:
    return load_catalog_dataframe(active_only=True, db_path=db_path)


def list_products(
    search: str | None = None,
    theme: str | None = None,
    category: str | None = None,
    is_active: bool | None = None,
    limit: int = 50,
    offset: int = 0,
    db_path: str | Path | None = None,
) -> dict[str, Any]:
    ensure_catalog_database(db_path)
    where_clauses: list[str] = []
    params: list[Any] = []

    if search:
        where_clauses.append("(LOWER(name) LIKE LOWER(?) OR LOWER(set_id) LIKE LOWER(?))")
        search_value = f"%{search.strip()}%"
        params.extend([search_value, search_value])
    if theme:
        where_clauses.append("LOWER(theme) = LOWER(?)")
        params.append(theme.strip())
    if category:
        where_clauses.append("LOWER(category) = LOWER(?)")
        params.append(category.strip())
    if is_active is not None:
        where_clauses.append("is_active = ?")
        params.append(int(is_active))

    where_sql = f"WHERE {' AND '.join(where_clauses)}" if where_clauses else ""
    columns_sql = ", ".join(PRODUCT_COLUMNS)

    with connect(db_path) as connection:
        total_row = connection.execute(
            f"SELECT COUNT(*) AS count FROM products {where_sql}",
            params,
        ).fetchone()
        rows = connection.execute(
            f"""
            SELECT {columns_sql}
            FROM products
            {where_sql}
            ORDER BY updated_at DESC, set_id ASC
            LIMIT ? OFFSET ?
            """,
            [*params, limit, offset],
        ).fetchall()

    return {
        "items": [row_to_product(row) for row in rows],
        "total": int(total_row["count"]),
        "limit": limit,
        "offset": offset,
    }


def list_product_options(db_path: str | Path | None = None) -> dict[str, list[str]]:
    ensure_catalog_database(db_path)

    with connect(db_path) as connection:
        theme_rows = connection.execute(
            """
            SELECT DISTINCT theme
            FROM products
            WHERE theme IS NOT NULL AND TRIM(theme) != ''
            ORDER BY LOWER(theme)
            """
        ).fetchall()
        category_rows = connection.execute(
            """
            SELECT DISTINCT category
            FROM products
            WHERE category IS NOT NULL AND TRIM(category) != ''
            ORDER BY LOWER(category)
            """
        ).fetchall()

    return {
        "themes": [row["theme"] for row in theme_rows],
        "categories": [row["category"] for row in category_rows],
    }


def get_product(set_id: str, db_path: str | Path | None = None) -> dict[str, Any] | None:
    ensure_catalog_database(db_path)
    columns_sql = ", ".join(PRODUCT_COLUMNS)
    with connect(db_path) as connection:
        row = connection.execute(
            f"SELECT {columns_sql} FROM products WHERE set_id = ?",
            [set_id],
        ).fetchone()
    return row_to_product(row) if row else None


def create_product(payload: dict[str, Any], db_path: str | Path | None = None) -> dict[str, Any]:
    ensure_catalog_database(db_path)
    record = normalize_product_payload(payload, include_set_id=True)
    if not record.get("set_id"):
        raise ValueError("set_id is required.")
    if not record.get("name"):
        raise ValueError("name is required.")
    if product_exists(str(record["set_id"]), db_path=db_path):
        raise KeyError(f"Product {record['set_id']} already exists.")

    insert_columns = ["set_id", *EDITABLE_PRODUCT_COLUMNS]
    insert_values = {column: record.get(column) for column in insert_columns}
    for column, default in {
        "has_valid_pieces": 0,
        "has_valid_price": 0,
        "available": 1,
        "is_active": 1,
    }.items():
        if insert_values.get(column) is None:
            insert_values[column] = default
    placeholders = ", ".join([f":{column}" for column in insert_columns])
    column_sql = ", ".join(insert_columns)

    with connect(db_path) as connection:
        connection.execute(
            f"""
            INSERT INTO products ({column_sql})
            VALUES ({placeholders})
            """,
            insert_values,
        )

    created_product = get_product(str(record["set_id"]), db_path=db_path)
    if created_product is None:
        raise RuntimeError("Product was not created.")
    return created_product


def update_product(set_id: str, payload: dict[str, Any], db_path: str | Path | None = None) -> dict[str, Any] | None:
    ensure_catalog_database(db_path)
    if not product_exists(set_id, db_path=db_path):
        return None

    record = normalize_product_payload(payload, include_set_id=False)
    record.pop("set_id", None)
    if not record:
        return get_product(set_id, db_path=db_path)

    assignments = ", ".join([f"{column} = :{column}" for column in record])
    record["set_id"] = set_id

    with connect(db_path) as connection:
        connection.execute(
            f"""
            UPDATE products
            SET {assignments}, updated_at = CURRENT_TIMESTAMP
            WHERE set_id = :set_id
            """,
            record,
        )

    return get_product(set_id, db_path=db_path)


def update_product_status(
    set_id: str,
    is_active: bool,
    db_path: str | Path | None = None,
) -> dict[str, Any] | None:
    ensure_catalog_database(db_path)
    if not product_exists(set_id, db_path=db_path):
        return None

    with connect(db_path) as connection:
        connection.execute(
            """
            UPDATE products
            SET is_active = ?, updated_at = CURRENT_TIMESTAMP
            WHERE set_id = ?
            """,
            [int(is_active), set_id],
        )

    return get_product(set_id, db_path=db_path)


def product_exists(set_id: str, db_path: str | Path | None = None) -> bool:
    initialize_database(db_path)
    with connect(db_path) as connection:
        row = connection.execute(
            "SELECT 1 FROM products WHERE set_id = ? LIMIT 1",
            [set_id],
        ).fetchone()
    return row is not None
