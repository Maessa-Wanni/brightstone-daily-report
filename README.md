# Brightstone Daily Report

A CLI tool that reads daily orders from a CSV file, calculates sales metrics (total orders, total revenue, top products, top customers, and category revenue), and exports the report as Markdown or JSON.

## Installation

```powershell
.venv\Scripts\Activate.ps1
pip install -e ".[dev]"
```

## Run the Tool

```powershell
python -m report --input data/orders.csv --output report.md --format markdown
```

## Run Tests

```powershell
python -m pytest -v
```