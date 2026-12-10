from dataclasses import dataclass

from report.exceptions import InvalidCsvError, ReportError
from report.reader import Order


# Summary metrics calculated from orders
@dataclass
class ReportSummary:
    total_orders: int
    total_revenue: float
    top_products: list[tuple[str, float]]
    top_customers: list[tuple[str, float]]
    revenue_by_category: dict[str, float]


# Validate orders list and each order once
def _validate_orders(orders: list[Order]) -> None:
    if not orders:
        raise InvalidCsvError("Orders list is empty.")
    for order in orders:
        ReportError.check_order(order)


# Return total number of orders
def get_total_orders(orders: list[Order]) -> int:
    _validate_orders(orders)
    return len(orders)


def get_total_revenue(orders: list[Order]) -> float:
    """Return total revenue across all orders."""
    _validate_orders(orders)
    return round(sum(order.quantity * order.price for order in orders), 2)

#Return top items sorted by revenue
def _top_by_field(orders: list[Order], attr: str, limit: int = 5) -> list[tuple[str, float]]:
    _validate_orders(orders)
    totals: dict[str, float] = {}
    for order in orders:
        name = getattr(order, attr)
        totals[name] = round(totals.get(name, 0.0) + (order.quantity * order.price), 2)
    return sorted(totals.items(), key=lambda x: x[1], reverse=True)[:limit]

#Return top products by revenue
def get_top_products(orders: list[Order], limit: int = 5) -> list[tuple[str, float]]:
    return _top_by_field(orders, "product", limit=limit)

#Return top customers by revenue.
def get_top_customers(orders: list[Order], limit: int = 5) -> list[tuple[str, float]]:
    return _top_by_field(orders, "customer", limit=limit)

#Return total revenue per category
def get_revenue_by_category(orders: list[Order]) -> dict[str, float]:
    _validate_orders(orders)
    totals: dict[str, float] = {}
    for order in orders:
        totals[order.category] = round(
            totals.get(order.category, 0.0) + (order.quantity * order.price), 2
        )
    return totals
