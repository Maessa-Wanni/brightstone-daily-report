# Technical Note — Brightstone Daily Report

## Architecture Choices

The project is split into focused modules under `src/report/` with clear responsibilities:

* `cli.py` parses command-line options, sets up `logging`, runs the workflow, and maps exceptions to exit codes.

* `reader.py` reads the CSV file, checks required headers, converts field values, and builds order records.

* `report.py` validates order values and calculates totals, top products, top customers, and category revenue.

* `writer.py` writes the resulting summary to Markdown or JSON.

* `exceptions.py` defines custom errors (`InvalidCsvError`, `MissingColumnError`, `ReportError`) and shared order checks.

* `__main__.py` provides the `python -m report` entry point.

Tests are separated into `tests/test_reader.py`, `tests/test_report.py`, `tests/test_writer.py`, and `tests/test_cli.py` with short functions so each module is easy to follow and maintain.

## Data Structure for Orders

Each order is represented as an `Order` record (`order_id`, `date`, `customer`, `product`, `category`, `quantity`, and `price`), and aggregated metrics are grouped in `ReportSummary` (`total_orders`, `total_revenue`, `top_products`, `top_customers`, and `revenue_by_category`). Typed records with named fields avoid raw dictionary key mistakes and keep calculations clear in tests and code reviews.

## Error Handling

The tool uses `logging` instead of `print` for runtime messages and separates failure types by exit code:

* `0`: Report generated successfully.

* `1`: Input or data error (missing/unreadable file, missing CSV columns, invalid row values, empty orders, or invalid `quantity` / `price` via `InvalidCsvError`, `MissingColumnError`, and `ReportError`).

* `2`: Configuration or unexpected runtime error.

## Deliberate Trade-Offs

* **Lightweight dependencies**: Used the Python standard library plus `pytest` rather than heavy frameworks to keep installation fast and behavior transparent.

* **Small test files**: Split tests across four files and kept functions concise so failures are quick to locate.

* **Staged validation**: `reader.py` handles file and CSV parsing, while `ReportError.check_order` validates numeric values before aggregation. As a result, a row with `quantity = 0` passes CSV parsing and fails during report calculation—still exiting cleanly with code `1`.

## Use of AI

I used AI to help write the use case, clarify error messages, discuss Python patterns and standard library behavior, and trace bugs in my tests, while writing the code myself.