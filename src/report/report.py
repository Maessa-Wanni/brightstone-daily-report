from report.reader import Order

from dataclasses import dataclass


# Summary metrics calculated from orders.
@dataclass
class ReportSummary:
    total_orders: int
    total_revenue: float
    top_products: list[tuple[str, float]]
    top_customers: list[tuple[str, float]]
    revenue_by_category: dict[str, float]


# Return the total number of orders
def get_total_orders(orders: list[Order]) -> int:
    return len(orders)


# Return the total revenue across all orders
def get_total_revenue(orders: list[Order]) -> float:
    return sum(order.quantity * order.price for order in orders)


# Return total revenue for each product category.
def get_revenue_by_category(orders: list[Order]) -> dict[str, float]:
    totals: dict[str, float] = {}
    for order in orders:
        revenue = order.quantity * order.price
        totals[order.category] = totals.get(order.category, 0.0) + revenue
    return totals


# Return top items sorted by total revenue descending.
def _top_by_revenue(orders: list[Order], attr: str, limit: int = 5) -> list[tuple[str, float]]:
    totals: dict[str, float] = {}
    for order in orders:
        key = str(getattr(order, attr))
        totals[key] = totals.get(key, 0.0) + (order.quantity * order.price)

    sorted_items = sorted(totals.items(), key=lambda item: item[1], reverse=True)
    return sorted_items[:limit]


# Return the top products by total revenue.
def get_top_products(orders: list[Order], limit: int = 5) -> list[tuple[str, float]]:
    return _top_by_revenue(orders, "product", limit=limit)


# Return the top customers by total revenue.
def get_top_customers(orders: list[Order], limit: int = 5) -> list[tuple[str, float]]:
    return _top_by_revenue(orders, "customer", limit=limit)
