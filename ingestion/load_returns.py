import csv
import logging

from decimal import Decimal
from datetime import date, datetime, timezone
from uuid import uuid4

from ingestion.db import get_connection
from ingestion.returns_config import FIELDS, expected_files


def read_returns():
    rows = []

    for path in expected_files():
        if not path.is_file():
            raise FileNotFoundError(f"Missing returns file: {path}")

        with path.open(encoding="utf-8", newline="") as file:
            reader = csv.DictReader(file)

            if reader.fieldnames != FIELDS:
                raise ValueError(f"Invalid CSV schema: {path}")

            before = len(rows)

            for row in reader:
                rows.append((
                    row["return_id"],
                    row["order_id"],
                    int(row["order_item_id"]),
                    row["product_id"],
                    date.fromisoformat(row["return_date"]),
                    row["return_reason"],
                    Decimal(row["refund_amount"]),
                    path.name
                ))

            if len(rows) == before:
                raise ValueError(f"Empty returns file: {path}")

    if len({row[0] for row in rows}) != len(rows):
        raise ValueError("Duplicate return IDs")

    return rows






def save_returns(rows):
    batch_id = uuid4()
    loaded_at = datetime.now(timezone.utc)

    with get_connection() as conn:
        conn.execute("CREATE SCHEMA IF NOT EXISTS raw")

        conn.execute("""
            CREATE TABLE IF NOT EXISTS raw.returns (
                return_id TEXT,
                order_id TEXT,
                order_item_id INTEGER,
                product_id TEXT,
                return_date DATE,
                return_reason TEXT,
                refund_amount NUMERIC(12, 2),
                source_file TEXT NOT NULL,
                ingestion_timestamp TIMESTAMPTZ NOT NULL,
                source_system TEXT NOT NULL,
                batch_id UUID NOT NULL
            )
        """)

        conn.execute("TRUNCATE TABLE raw.returns")

        with conn.cursor() as cur:
            with cur.copy("""
                COPY raw.returns FROM STDIN
            """) as copy:
                for row in rows:
                    copy.write_row(
                        (*row, loaded_at, "returns_csv", batch_id)
                    )

    logging.info("SUCCESS: batch=%s rows=%s", batch_id, len(rows))






def main():
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(message)s"
    )

    try:
        rows = read_returns()
        save_returns(rows)

    except Exception:
        logging.exception("Returns ingestion failed")
        raise


if __name__ == "__main__":
    main()