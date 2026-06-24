from pathlib import Path
import sqlite3

DB_PATH = Path(__file__).resolve().parents[1] / "data" / "db" / "analytics.db"


def city_kpi(city: str) -> None:
    query = (
        "SELECT COUNT(*) AS num_customers, "
        "AVG(monthly_spend) AS avg_spend, "
        "SUM(churned) AS churned_count "
        "FROM customers_raw WHERE city = ?"
    )
    with sqlite3.connect(DB_PATH) as conn:
        cursor = conn.cursor()
        cursor.execute(query, (city,))
        num_customers, avg_spend, churned_count = cursor.fetchone()

    print(f"city={city}")
    print(f"num_customers={num_customers}")
    print(f"avg_spend={avg_spend}")
    print(f"churned_count={churned_count}")


if __name__ == "__main__":
    city_kpi("Mumbai")
    city_kpi("Mumbai' OR 1=1 --")
