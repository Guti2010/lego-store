from __future__ import annotations

import argparse
import json

from engine.catalog_repository import (
    count_products,
    initialize_database,
    load_products_from_csv,
    resolve_csv_path,
    resolve_db_path,
)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Inicializa SQLite y migra data/products.csv a products.")
    parser.add_argument("--db", default=None, help="Ruta de la DB SQLite. Default: LEGO_DB_PATH o backend/storage.")
    parser.add_argument("--csv", default=None, help="Ruta del CSV de productos. Default: LEGO_PRODUCTS_CSV o data/products.csv.")
    parser.add_argument(
        "--replace",
        action="store_true",
        help="Actualiza productos existentes desde CSV. Por defecto solo inserta nuevos set_id.",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    db_path = resolve_db_path(args.db)
    csv_path = resolve_csv_path(args.csv)
    initialize_database(db_path)
    result = load_products_from_csv(
        csv_path=csv_path,
        db_path=db_path,
        replace_existing=args.replace,
    )
    result["active_products"] = count_products(db_path, active_only=True)
    print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
