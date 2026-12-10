from dataclasses import dataclass

from report.exceptions import InvalidCsvError


# Summary metrics calculated from orders.
@dataclass
class ReportSummary:
    total_orders: int
    total_revenue: float
    top_products: list[tuple[str, float]]
    top_customers: list[tuple[str, float]]
    revenue_by_category: dict[str, float]


# Ensure orders list is not empty.
def _validate_orders(orders: list[dict[str, object]]) -> None:
    if not orders:
        raise InvalidCsvError("Orders list is empty; cannot generate report.")


# Return total number of orders.
def get_total_orders(orders: list[dict[str, object]]) -> int:
    _validate_orders(orders)
    return len(orders)


# Return total revenue across all orders.
def get_total_revenue(orders: list[dict[str, object]]) -> float:
    _validate_orders(orders)
    total = 0.0
    for order in orders:
        amount = order.get("total_amount", 0.0)
        if not isinstance(amount, (int, float)) or amount < 0:
            raise InvalidCsvError(f"Invalid order total_amount: {amount}")
        total += float(amount)
    return round(total, 2)


# Aggregate revenue by a given field and return top N items.
def _top_by_revenue(
        orders: list[dict[str, object]],
        key_field: str,
        limit: int = 5,
) -> list[tuple[str, float]]:
    _validate_orders(orders)
    totals: dict[str, float] = {}
    for order in orders:
        name = str(order.get(key_field, "")).strip()
        amount = order.get("total_amount", 0.0)
        if not name:
            raise InvalidCsvError(f"Missing value for field '{key_field}'.")
        if not isinstance(amount, (int, float)) or amount < 0:
            raise InvalidCsvError(f"Invalid amount for '{name}': {amount}")
        totals[name] = round(totals.get(name, 0.0) + float(amount), 2)

    sorted_items = sorted(totals.items(), key=lambda item: item[1], reverse=True)
    return sorted_items[:limit]


# Return top products ranked by revenue.
def get_top_products(orders: list[dict[str, object]], limit: int = 5) -> list[tuple[str, float]]:
    return _top_by_revenue(orders, "product_name", limit=limit)


# Return top customers ranked by revenue.
def get_top_customers(orders: list[dict[str, object]], limit: int = 5) -> list[tuple[str, float]]:
    return _top_by_revenue(orders, "customer_name", limit=limit)


# Return total revenue grouped by product category.
def get_revenue_by_category(orders: list[dict[str, object]]) -> dict[str, float]:
    _validate_orders(orders)
    totals: dict[str, float] = {}
    for order in orders:
        category = str(order.get("category", "")).strip()
        amount = order.get("total_amount", 0.0)
        if not category:
            raise InvalidCsvError("Missing category value in order.")
        if not isinstance(amount, (int, float)) or amount < 0:
            raise InvalidCsvError(f"Invalid amount in category '{category}': {amount}")
        totals[category] = round(totals.get(category, 0.0) + float(amount), 2)
    return totals
