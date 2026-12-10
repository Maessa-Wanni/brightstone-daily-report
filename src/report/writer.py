import json
from pathlib import Path

from report.exceptions import InvalidCsvError
from report.report import ReportSummary


# Create output folder if it does not exist.
def _make_output_dir(output_path: Path) -> None:
    try:
        output_path.parent.mkdir(parents=True, exist_ok=True)
    except OSError as exc:
        raise InvalidCsvError(
            f"Cannot create output directory '{output_path.parent}': {exc}"
        ) from exc


# Save report summary as a JSON file.
def write_json_report(summary: ReportSummary, output_path_str: str) -> Path:
    output_path = Path(output_path_str)
    _make_output_dir(output_path)
    # Map tuples to named dicts so JSON consumers see explicit field names instead of arrays.
    payload = {
        "total_orders": summary.total_orders,
        "total_revenue": summary.total_revenue,
        "top_products": [
            {"product": name, "revenue": amount} for name, amount in summary.top_products
        ],
        "top_customers": [
            {"customer": name, "revenue": amount} for name, amount in summary.top_customers
        ],
        "revenue_by_category": summary.revenue_by_category,
    }

    try:
        with output_path.open(mode="w", encoding="utf-8") as file:
            json.dump(payload, file, indent=2, ensure_ascii=False)
    except OSError as exc:
        raise InvalidCsvError(f"Failed writing JSON report to '{output_path}': {exc}") from exc

    return output_path


# Save report summary as a Markdown file.
def write_markdown_report(summary: ReportSummary, output_path_str: str) -> Path:
    output_path = Path(output_path_str)
    _make_output_dir(output_path)
    # Collect lines in a list first so section formatting stays clean and easy to inspect.
    lines: list[str] = [
        "# Daily Orders Report",
        "",
        f"- **Total Orders:** {summary.total_orders}",
        f"- **Total Revenue:** {summary.total_revenue}",
        "",
        "## Top 5 Products",
    ]
    for name, amount in summary.top_products:
        lines.append(f"- {name}: {amount}")

    lines.extend(["", "## Top 5 Customers"])
    for name, amount in summary.top_customers:
        lines.append(f"- {name}: {amount}")

    lines.extend(["", "## Revenue by Category"])
    for category, amount in summary.revenue_by_category.items():
        lines.append(f"- {category}: {amount}")

    try:
        with output_path.open(mode="w", encoding="utf-8") as file:
            # Join with newlines and end with a trailing newline for clean text files.
            file.write("\n".join(lines) + "\n")
    except OSError as exc:
        raise InvalidCsvError(f"Failed writing Markdown report to '{output_path}': {exc}") from exc

    return output_path
