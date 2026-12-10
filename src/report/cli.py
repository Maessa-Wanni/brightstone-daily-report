import argparse
import logging
from report.exceptions import InvalidCsvError, MissingColumnError
from report.reader import read_orders

logger = logging.getLogger(__name__)


# Build and return the argument parser for the daily report CLI.
def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="report",
        description="Generate a daily order report in Markdown or JSON.",
    )
    parser.add_argument(
        "--input",
        default="data/orders.csv",
        help="Path to the input orders CSV file (default: data/orders.csv).",
    )
    parser.add_argument(
        "--output",
        default="output/report.md",
        help="Path to the output report file (default: output/report.md).",
    )
    parser.add_argument(
        "--format",
        choices=["markdown", "json"],
        default="markdown",
        help="Output format: markdown or json (default: markdown).",
    )
    return parser


def main() -> int:
    # Run the Command Line Interface main point.
    # for example python -m report --help
    # Run the CLI and return an exit code (0=ok, 1=input, 2=config)
    logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
    parser = build_parser()
    args = parser.parse_args()

    try:
        orders = read_orders(args.input)
    except (InvalidCsvError, MissingColumnError) as exc:
        logger.error("Input error: %s", exc)
        return 1

    logger.info("Loaded %d orders from %s", len(orders), args.input)
    return 0
