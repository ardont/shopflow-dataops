import logging
from uuid import uuid4
from datetime import datetime, timezone

from psycopg import sql
from ingestion.db import get_connection


TABLES = {
    "customers": [
        "customer_id",
        "customer_unique_id",
        "customer_zip_code_prefix",
        "customer_city",
        "customer_state"
    ],
    "orders": [
        "order_id",
        "customer_id",
        "order_status",
        "order_purchase_timestamp",
        "order_approved_at",
        "order_delivered_carrier_date",
        "order_delivered_customer_date",
        "order_estimated_delivery_date"
    ],
    "order_items": [
        "order_id",
        "order_item_id",
        "product_id",
        "seller_id",
        "shipping_limit_date",
        "price",
        "freight_value"
    ],

    "products": [
        "product_id",
        "product_category_name",
        "product_name_lenght",
        "product_description_lenght",
        "product_photos_qty",
        "product_weight_g",
        "product_length_cm",
        "product_height_cm",
        "product_width_cm"
    ]
}

BATCH_SIZE = 5000






def load_table(source, target, table, columns, batch_id, loaded_at):
    source_table = sql.Identifier("ops", table)
    target_table = sql.Identifier("raw", table)

    target.execute(
        sql.SQL("""
            CREATE TABLE IF NOT EXISTS {} (
                LIKE {},
                ingestion_timestamp TIMESTAMPTZ NOT NULL,
                source_system TEXT NOT NULL,
                batch_id UUID NOT NULL
            )
        """).format(target_table, source_table)
    )

    target.execute(
        sql.SQL("TRUNCATE TABLE {}").format(target_table)
    )

    read_query = sql.SQL("SELECT {} FROM {}").format(
        sql.SQL(", ").join(map(sql.Identifier, columns)),
        source_table
    )

    target_columns = columns + [
        "ingestion_timestamp",
        "source_system",
        "batch_id"
    ]

    copy_query = sql.SQL("COPY {} ({}) FROM STDIN").format(
        target_table,
        sql.SQL(", ").join(map(sql.Identifier, target_columns))
    )

    count = 0

    with source.cursor(name=f"read_{table}") as reader:
        reader.execute(read_query)


        with target.cursor() as writer:
            with writer.copy(copy_query) as copy:
                while True:
                    rows = reader.fetchmany(BATCH_SIZE)

                    if not rows:
                        break

                    for row in rows:
                        copy.write_row(
                            (*row, loaded_at, "olist_postgres", batch_id)
                        )

                    count += len(rows)

    logging.info("Prepared %s: %s rows", table, count)
    return count








def main():
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(message)s"
    )

    batch_id = uuid4()
    loaded_at = datetime.now(timezone.utc)




    try:
        with get_connection() as source, get_connection() as target:
            source.execute(
                "SET TRANSACTION ISOLATION LEVEL REPEATABLE READ, READ ONLY"
            )

            target.execute("CREATE SCHEMA IF NOT EXISTS raw")

            total = 0

            for table, columns in TABLES.items():
                total += load_table(
                    source, target, table, columns,
                    batch_id, loaded_at
                )




        logging.info("SUCCESS: batch=%s rows=%s", batch_id, total)

    except Exception:
        logging.exception("Ingestion failed")
        raise


if __name__ == "__main__":
    main()