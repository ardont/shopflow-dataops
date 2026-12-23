import csv
import random

from datetime import timedelta

from ingestion.db import get_connection
from ingestion.returns_config import FIELDS, expected_files


def main():
    rng = random.Random(42)

    with get_connection() as conn:
        rows = conn.execute("""
            SELECT
                i.order_id,
                i.order_item_id,
                i.product_id,
                i.price,
                o.order_delivered_customer_date
            FROM ops.order_items AS i
            JOIN ops.orders AS o
                ON i.order_id = o.order_id
            WHERE i.order_item_id = 1
                AND o.order_status = 'delivered'
                AND o.order_delivered_customer_date
                    >= o.order_purchase_timestamp
                AND i.price > 0
                AND i.product_id IS NOT NULL
            ORDER BY md5(i.order_id)
            LIMIT 2000
        """).fetchall()

    paths = expected_files()

    for index, path in enumerate(paths):
        path.parent.mkdir(parents=True, exist_ok=True)

        with path.open("w", encoding="utf-8", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(FIELDS)

            for order_id, item_id, product_id, price, delivered_at in rows[index::3]:
                return_date = delivered_at.date() + timedelta(
                    days=rng.randint(1, 14)
                )

                writer.writerow([
                    f"RET-{order_id}",
                    order_id,
                    item_id,
                    product_id,
                    return_date.isoformat(),
                    rng.choice(["damaged", "wrong_item", "not_as_described"]),
                    price
                ])

        print("Created:", path)


if __name__ == "__main__":
    main()