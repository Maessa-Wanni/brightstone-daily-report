from dataclasses import dataclass

from report.exceptions import InvalidCsvError, ReportError
from report.reader import Order


@dataclass
class ReportSummary:
    total_orders: int
    total_revenue: float
    top_products: list[tuple[str, float]]
    top_customers: list[tuple[str, float]]
    revenue_by_category: dict[str, float]


def _validate_orders(orders: list[Order]) -> None:
    if not orders:
        raise InvalidCsvError("Orders list is empty.")
    for order in orders:
        ReportError.check_order(order)

def _order_amount(order: Order) -> float:
    return order.quantity * order.price

def get_total_orders(orders: list[Order]) -> int:
    _validate_orders(orders)
    return len(orders)


def get_total_revenue(orders: list[Order]) -> float:
    _validate_orders(orders)
    total = sum(_order_amount(order) for order in orders)
    return round(float(total), 2)


def _sum_by_field(orders: list[Order], attr: str) -> dict[str, float]:
    _validate_orders(orders)
    totals: dict[str, float] = {}
    for order in orders:
        key = getattr(order, attr)
        totals[key] = totals.get(key, 0.0) + _order_amount(order)
    return {key: round(value, 2) for key, value in totals.items()}

def _top_by_field(orders: list[Order], attr: str, limit: int = 5) -> list[tuple[str, float]]:

    totals= _sum_by_field(orders, attr)
    ranked = sorted(totals.items(), key=lambda item: (-item[1], item[0]))
    return ranked[:limit]

def get_top_products(orders: list[Order], limit: int = 5) -> list[tuple[str, float]]:
    return _top_by_field(orders, "product", limit=limit)


def get_top_customers(orders: list[Order], limit: int = 5) -> list[tuple[str, float]]:
    return _top_by_field(orders, "customer", limit=limit)


def get_revenue_by_category(orders: list[Order]) -> dict[str, float]:
    totals = _sum_by_field(orders, "category")
    # Highest revenue first; swap to `key=lambda item: item[0]` if alphabetical is required.
    return dict(sorted(totals.items(), key=lambda item: (-item[1], item[0])))
