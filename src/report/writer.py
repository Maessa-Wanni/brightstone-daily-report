import json
from pathlib import Path

from report.report import ReportSummary


# Create output folder if it does not exist.
def _make_output_dir(output_path: Path) -> None:
    output_path.parent.mkdir(parents=True, exist_ok=True)


# Save report summary as a JSON file.
def write_json_report(summary: ReportSummary, output_path_str: str) -> Path:
    output_path = Path(output_path_str)
    _make_output_dir(output_path)

    payload = {
        "total_orders": summary.total_orders,
        "total_revenue": summary.total_revenue,
        "top_products": [
            {"product": name, "revenue": amount}
            for name, amount in summary.top_products
        ],
        "top_customers": [
            {"customer": name, "revenue": amount}
            for name, amount in summary.top_customers
        ],
        "revenue_by_category": summary.revenue_by_category,
    }

    with output_path.open(mode="w", encoding="utf-8") as file:
        json.dump(payload, file, indent=2, ensure_ascii=False)

    return output_path


# Save report summary as a Markdown file.
def write_markdown_report(summary: ReportSummary, output_path_str: str) -> Path:
    output_path = Path(output_path_str)
    _make_output_dir(output_path)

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

    with output_path.open(mode="w", encoding="utf-8") as file:
        file.write("\n".join(lines) + "\n")

    return output_path
