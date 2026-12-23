import os
import sys
import subprocess

from pathlib import Path
from dotenv import load_dotenv


ROOT = Path(__file__).resolve().parents[1]


def main():
    load_dotenv(ROOT / ".env")

    os.environ["DBT_ENV_SECRET_POSTGRES_PASSWORD"] = (
        os.environ["POSTGRES_PASSWORD"]
    )

    subprocess.run(
        [
            "dbt",
            *sys.argv[1:],
            "--project-dir", str(ROOT / "dbt"),
            "--profiles-dir", str(ROOT / "dbt")
        ],
        check=True,
        cwd=ROOT
    )


if __name__ == "__main__":
    main()