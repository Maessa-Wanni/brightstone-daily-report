import pytest

from report.exceptions import InvalidCsvError, ReportError
from report.reader import Order
from report.report import (
    ReportSummary,
    get_revenue_by_category,
    get_top_customers,
    get_top_products,
    get_total_orders,
    get_total_revenue,
)

ORDERS = [
    Order("1", "2026-12-06", "C1", "P1", "CatA", 2, 100.0),
    Order("2", "2026-12-06", "C2", "P2", "CatB", 1, 50.0),
]


def test_totals_and_category() -> None:
    assert get_total_orders(ORDERS) == 2
    assert get_revenue_by_category(ORDERS) == {"CatA": 200.0, "CatB": 50.0}


def test_category_sorting_with_unsorted_input() -> None:
    orders = [
        Order("1", "2026-12-06", "C1", "P1", "Overig", 1, 125.0),
        Order("2", "2026-12-06", "C2", "P2", "Computer", 1, 658.9),
    ]
    result = get_revenue_by_category(orders)
    assert list(result.items()) == [("Computer", 658.9), ("Overig", 125.0)]


def test_top_products() -> None:
    assert get_top_products(ORDERS, limit=1) == [("P1", 200.0)]


def test_empty_and_invalid_order() -> None:
    with pytest.raises(InvalidCsvError):
        get_total_orders([])
    with pytest.raises(ReportError):
        ReportError.check_order(Order("3", "2026-12-06", "C", "P", "Cat", -1, 10.0))


def test_zero_qty_raises_in_report() -> None:
    orders = [Order("1", "2026-12-06", "Cust", "Prod", "Cat", 0, 10.0)]
    with pytest.raises(ReportError):
        get_total_revenue(orders)


def test_negative_price_raises() -> None:
    with pytest.raises(ReportError):
        ReportError.check_order(Order("4", "2026-12-06", "C", "P", "Cat", 1, -5.0))


def test_total_revenue_and_top_customers() -> None:
    assert get_total_revenue(ORDERS) == 250.0
    assert get_top_customers(ORDERS, limit=1) == [("C1", 200.0)]


def test_report_summary_fields() -> None:
    s = ReportSummary(2, 250.0, [("P1", 200.0)], [("C1", 200.0)], {"CatA": 200.0})
    assert s.total_orders == 2
    assert s.total_revenue == 250.0
