import sys
import sqlite3
from pathlib import Path

import pytest

ROOT_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT_DIR))

from src import kpi_city


def create_test_db(tmp_path: Path) -> Path:
    db_path = tmp_path / "analytics.db"
    conn = sqlite3.connect(db_path)
    conn.execute(
        "CREATE TABLE customers_raw(customer_id INTEGER, city TEXT, monthly_spend REAL, churned INTEGER)"
    )
    conn.executemany(
        "INSERT INTO customers_raw VALUES (?, ?, ?, ?)",
        [
            (1, "Mumbai", 120.0, 0),
            (2, "Mumbai", 180.0, 0),
            (3, "Delhi", 150.0, 1),
        ],
    )
    conn.commit()
    conn.close()
    return db_path


def test_city_kpi_happy_path(tmp_path: Path, monkeypatch, capsys):
    db_path = create_test_db(tmp_path)
    monkeypatch.setattr(kpi_city, "DB_PATH", db_path)

    kpi_city.city_kpi("Mumbai")
    output = capsys.readouterr().out

    assert "city=Mumbai" in output
    assert "num_customers=2" in output
    assert "churned_count=0" in output


def test_city_kpi_injection_attempt(tmp_path: Path, monkeypatch, capsys):
    db_path = create_test_db(tmp_path)
    monkeypatch.setattr(kpi_city, "DB_PATH", db_path)

    kpi_city.city_kpi("Mumbai' OR 1=1 --")
    output = capsys.readouterr().out

    assert "num_customers=0" in output
    assert "city=Mumbai' OR 1=1 --" in output
