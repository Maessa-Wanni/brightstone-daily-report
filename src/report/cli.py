import argparse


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

def main() -> None:
    #Run the Command Line Interface main point.
    # for example python -m report --help
    parser = build_parser()
    args = parser.parse_args()
    _ = args