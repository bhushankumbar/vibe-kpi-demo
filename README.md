# Vibe KPI Demo

## Setup

Install dependencies:

```bash
pip install -r requirements.txt
```

## ETL

Load the sample CSV into SQLite:

```bash
python src/etl_load_sqlite.py
```

## KPI

Run the KPI script:

```bash
python src/kpi_city.py
```

## Tests

Run pytest:

```bash
pytest
```
