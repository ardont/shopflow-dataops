from pathlib import Path
from datetime import datetime, timezone, timedelta


ROOT = Path(__file__).resolve().parents[1]
RETURNS_DIR = ROOT / "data" / "returns" / "incoming"

FIELDS = [
    "return_id",
    "order_id",
    "order_item_id",
    "product_id",
    "return_date",
    "return_reason",
    "refund_amount"
]


def expected_files():
    today = datetime.now(timezone.utc).date()

    return [
        RETURNS_DIR / f"returns_{today - timedelta(days=n)}.csv"
        for n in (3, 2, 1)
    ]