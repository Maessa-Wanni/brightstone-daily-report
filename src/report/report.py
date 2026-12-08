from report.reader import Order


def get_total_orders(orders: list[Order]) -> int:
    #Return the total number of orders
    return len(orders)


def get_total_revenue(orders: list[Order]) -> float:
    #Return the total revenue across all orders
    return sum(order.quantity * order.price for order in orders)