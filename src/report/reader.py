import csv
from dataclasses import dataclass
from pathlib import Path

from report.exceptions import InvalidCsvError, MissingColumnError

REQUIRED_COLUMNS = {
    "order_id",
    "date",
    "customer",
    "product",
    "category",
    "quantity",
    "price",
}


@dataclass
class Order:
    order_id: str
    date: str
    customer: str
    product: str
    category: str
    quantity: int
    price: float


def read_orders(csv_path: str) -> list[Order]:
    orders: list[Order] = []
    path = Path(csv_path)
    try:
        with path.open(mode="r", encoding="utf-8", newline="") as file:
            reader = csv.DictReader(file)
            if not reader.fieldnames:
                raise InvalidCsvError(f"CSV file is empty or has no header: {path}")

            missing = REQUIRED_COLUMNS - set(reader.fieldnames)
            if missing:
                raise MissingColumnError(
                    f"Missing required columns in {path}: {', '.join(sorted(missing))}"
                )
            for row in reader:
                if not any(value.strip() for value in row.values() if isinstance(value, str)):
                    continue
                orders.append(
                    Order(
                        order_id=row["order_id"].strip(),
                        date=row["date"].strip(),
                        customer=row["customer"].strip(),
                        product=row["product"].strip(),
                        category=row["category"].strip(),
                        quantity=int(row["quantity"].strip()),
                        price=float(row["price"].strip()),
                    )
                )

    except FileNotFoundError as exc:
        raise InvalidCsvError(f"Orders file not found: {path}") from exc
    except UnicodeDecodeError as exc:
        raise InvalidCsvError(f"Invalid UTF-8 encoding in file: {path}") from exc
    except (KeyError, ValueError) as exc:
        raise InvalidCsvError(f"Invalid order row data in file: {path}") from exc
    return orders
