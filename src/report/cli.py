import argparse
import logging

from report.exceptions import InvalidCsvError, MissingColumnError
from report.reader import read_orders
from report.report import (
    ReportSummary,
    get_revenue_by_category,
    get_top_customers,
    get_top_products,
    get_total_orders,
    get_total_revenue,
)
from report.writer import write_json_report, write_markdown_report

# Create a module-scoped logger so log messages show where they came from.
logger = logging.getLogger(__name__)


# Create the CLI argument parser.
def build_parser() -> argparse.ArgumentParser:
    # Configure CLI options with sensible defaults for daily order files.
    parser = argparse.ArgumentParser(
        prog="report",
        description="Generate a daily order report in Markdown or JSON.",
    )
    parser.add_argument(
        "--input",
        default="data/orders.csv",
        help="Path to the input CSV file.",
    )
    parser.add_argument(
        "--output",
        default="output/report.md",
        help="Path to the output report file.",
    )
    parser.add_argument(
        "--format",
        choices=["markdown", "json"],
        default="markdown",
        help="Output format (markdown or json).",
    )
    return parser


# Run the CLI and return exit code (0 = ok, 1 = input issue, 2 = config/unexpected error).
def main() -> int:
    # Show INFO and higher logs as "<LEVEL>: <message>" instead of raw print or default format.
    logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
    # Build the CLI parser separately so options and defaults stay easy to read and test.
    parser = build_parser()
    # Read the arguments passed on the command line into a clean object.
    args = parser.parse_args()

    try:
        orders = read_orders(args.input)
        summary = ReportSummary(
            total_orders=get_total_orders(orders),
            total_revenue=get_total_revenue(orders),
            top_products=get_top_products(orders),
            top_customers=get_top_customers(orders),
            revenue_by_category=get_revenue_by_category(orders),
        )

        if args.format == "json":
            saved_path = write_json_report(summary, args.output)
        else:
            saved_path = write_markdown_report(summary, args.output)

    except (InvalidCsvError, MissingColumnError) as exc:
        logger.error("Input or data error: %s", exc)
        return 1
    except Exception as exc:
        logger.error("Configuration or unexpected error: %s", exc)
        return 2

    logger.info("Report saved to %s", saved_path)
    return 0
