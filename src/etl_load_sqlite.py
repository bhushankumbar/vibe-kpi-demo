from pathlib import Path
import sqlite3
import pandas as pd

BASE_DIR = Path(__file__).resolve().parents[1]
CSV_PATH = BASE_DIR / "data" / "raw" / "customers_raw.csv"
DB_PATH = BASE_DIR / "data" / "db" / "analytics.db"


def load_csv_to_sqlite(csv_path: Path, db_path: Path) -> None:
    df = pd.read_csv(csv_path)
    db_path.parent.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(db_path) as conn:
        df.to_sql(
            "customers_raw",
            conn,
            if_exists="replace",
            index=False,
            dtype={
                "customer_id": "INTEGER",
                "city": "TEXT",
                "monthly_spend": "REAL",
                "churned": "INTEGER",
            },
        )


if __name__ == "__main__":
    load_csv_to_sqlite(CSV_PATH, DB_PATH)
    print(f"Loaded {CSV_PATH} into {DB_PATH}")
