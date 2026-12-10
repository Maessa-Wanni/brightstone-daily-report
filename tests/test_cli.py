import json
from pathlib import Path
import sys

import pytest

from report.cli import main
from report.exceptions import ReportError
from report.reader import Order
from report.report import (
    ReportSummary,
    get_revenue_by_category,
    get_top_customers,
    get_top_products,
    get_total_orders,
    get_total_revenue,
)
from report.writer import write_json_report


def test_cli_ok(tmp_path: Path, monkeypatch) -> None:
    csv_file = tmp_path / "orders.csv"
    csv_file.write_text(
        "order_id,date,customer,product,category,quantity,price\n"
        "ORD-1,2026-12-06,Van Dijk Retail,Scanner,Hardware,2,100.0\n",
        encoding="utf-8",
    )
    out_file = tmp_path / "report.md"
    monkeypatch.setattr(sys, "argv", ["report", "--input", str(csv_file), "--output", str(out_file)])

    assert main() == 0
    assert out_file.exists()


def test_cli_bad_input(tmp_path: Path, monkeypatch) -> None:
    monkeypatch.setattr(
        sys,
        "argv",
        ["report", "--input", str(tmp_path / "missing.csv"), "--output", str(tmp_path / "out.md")],
    )

    assert main() == 1


def test_cli_unexpected_error(monkeypatch) -> None:
    def boom(_path: str):
        raise RuntimeError("boom")

    monkeypatch.setattr("report.cli.read_orders", boom)
    monkeypatch.setattr(sys, "argv", ["report", "--input", "x.csv"])

    assert main() == 2


def test_write_json_report(tmp_path: Path) -> None:
    orders = [
        Order(
            order_id="ORD-1",
            date="2026-12-06",
            customer="Van Dijk Retail",
            product="Scanner",
            category="Hardware",
            quantity=2,
            price=100.0,
        )
    ]
    summary = ReportSummary(
        total_orders=get_total_orders(orders),
        total_revenue=get_total_revenue(orders),
        top_products=get_top_products(orders),
        top_customers=get_top_customers(orders),
        revenue_by_category=get_revenue_by_category(orders),
    )

    out_file = tmp_path / "report.json"
    write_json_report(summary, str(out_file))

    data = json.loads(out_file.read_text(encoding="utf-8"))
    assert data["total_orders"] == 1
    assert data["total_revenue"] == 200.0


def test_check_order_rejects_bad_quantity() -> None:
    bad_order = Order(
        order_id="ORD-2",
        date="2026-12-06",
        customer="Test",
        product="Item",
        category="Supplies",
        quantity=-1,
        price=20.0,
    )

    with pytest.raises(ReportError):
        ReportError.check_order(bad_order)
