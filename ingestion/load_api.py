import logging
from uuid import uuid4
from datetime import datetime, timezone

import requests
from psycopg.types.json import Jsonb
from ingestion.db import get_connection


API_URL = "https://dummyjson.com/products"
PAGE_SIZE = 50

REQUIRED_FIELDS = {
    "id",
    "title",
    "category",
    "price",
    "stock",
    "rating"
}


def fetch_products():
    products = []
    skip = 0
    expected_total = None

    while True:
        response = requests.get(
            API_URL,
            params={
                "limit": PAGE_SIZE,
                "skip": skip
            },
            timeout=30
        )

        response.raise_for_status()

        data = response.json()
        page = data["products"]

        if expected_total is None:
            expected_total = data["total"]

        if data["total"] != expected_total:
            raise ValueError("API total changed during ingestion")

        if not page:
            raise ValueError("Empty API page")

        for product in page:
            missing = REQUIRED_FIELDS - product.keys()

            if missing:
                raise ValueError(f"Missing fields: {missing}")

            products.append(product)

        skip += len(page)

        logging.info("Fetched %s/%s products", skip, expected_total)

        if skip >= expected_total:
            break

    if len(products) != expected_total:
        raise ValueError("Product count mismatch")

    if len({p["id"] for p in products}) != len(products):
        raise ValueError("Duplicate product IDs")

    return products








def save_products(products):
    batch_id = uuid4()
    loaded_at = datetime.now(timezone.utc)

    with get_connection() as conn:
        conn.execute("CREATE SCHEMA IF NOT EXISTS raw")

        conn.execute("""
            CREATE TABLE IF NOT EXISTS raw.api_products (
                api_product_id INTEGER NOT NULL,
                payload JSONB NOT NULL,
                ingestion_timestamp TIMESTAMPTZ NOT NULL,
                source_system TEXT NOT NULL,
                batch_id UUID NOT NULL
            )
        """)

        conn.execute("TRUNCATE TABLE raw.api_products")

        rows = [
            (
                product["id"],
                Jsonb(product),
                loaded_at,
                "dummyjson_api",
                batch_id
            )
            for product in products
        ]

        with conn.cursor() as cur:
            cur.executemany("""
                INSERT INTO raw.api_products (
                    api_product_id,
                    payload,
                    ingestion_timestamp,
                    source_system,
                    batch_id
                )
                VALUES (%s, %s, %s, %s, %s)
            """, rows)

    logging.info(
        "SUCCESS: batch=%s rows=%s",
        batch_id,
        len(products)
    )









def main():
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(message)s"
    )

    try:
        products = fetch_products()
        save_products(products)

    except Exception:
        logging.exception("API ingestion failed")
        raise


if __name__ == "__main__":
    main()