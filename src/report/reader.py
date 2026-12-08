import csv
from pathlib import Path
from dataclasses import dataclass

@dataclass
class Order:
    order_id :str
    date: str
    customer:str
    product:str
    category:str
    quantity:int
    price:float

def read_orders(csv_path :str) -> list[Order]:
    orders:list[Order] = []
    path = Path(csv_path)
    with path.open (mode="r", encoding="utf-8",newline="" ) as file:
        reader = csv.DictReader(file)
        for row in reader:
           order = Order(
               order_id = row["order_id"].strip(),
               date=row["date"].strip(),
               customer=row["customer"].strip(),
               product=row["product"].strip(),
               category=row["category"].strip(),
               quantity=int(row["quantity"].strip()),
               price=float(row["price"].strip()),
           )
           orders.append(order)
    return orders