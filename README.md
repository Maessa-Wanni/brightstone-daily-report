Brightstone Daily Report

A command-line interface (CLI) tool built in Python to read daily order data from CSV files, calculate key sales and revenue summaries, and export reports in Markdown or JSON format.

What It Does

Reads and validates order data from a CSV file (order_id, date, customer, product, category, quantity, price).

Computes daily report metrics, including:

Total number of orders

Total revenue

Top products by revenue

Top customers by revenue

Revenue breakdown by category

Exports formatted reports to Markdown (.md) or JSON (.json).

Uses structured logging instead of raw print statements for clear operational feedback.

Handles input, validation, and unexpected errors cleanly with explicit exit codes.

Project Structure

brightstone-daily-report/
├── src/
│   └── report/
│       ├── __init__.py
│       ├── __main__.py
│       ├── cli.py
│       ├── exceptions.py
│       ├── reader.py
│       ├── report.py
│       └── writer.py
├── tests/
│   ├── test_cli.py
│   ├── test_reader.py
│   ├── test_report.py
│   └── test_writer.py
├── pyproject.toml
└── README.md


Setup & Installation

Open a terminal in the project root directory and activate your virtual environment:

.venv\Scripts\Activate.ps1


Install the project and test dependencies in editable mode:

pip install -e ".[dev]"


Usage

Run the CLI via Python module execution:

python -m report --input path/to/orders.csv --output path/to/report.md --format markdown


Options

--input: Path to the input CSV file containing order records.

--output: Path to the output report file.

--format: Output format (markdown or json).

Examples

Generate a Markdown report:

python -m report --input data/orders.csv --output output/daily_report.md --format markdown


Generate a JSON report:

python -m report --input data/orders.csv --output output/daily_report.json --format json


Exit Codes

Code

Meaning

0

Success — report generated without errors

1

Input or data validation error (e.g., missing file, missing/invalid columns, bad rows, or invalid order values)

2

Configuration or unexpected runtime error

Running Tests & Coverage

Run the test suite with pytest:

python -m pytest -v


Run tests with coverage reporting:

python -m pytest --cov=src/report --cov-report=term-missing -v
