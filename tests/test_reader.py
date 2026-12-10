from pathlib import Path
import pytest
from report.reader import Order

from report.exceptions import InvalidCsvError, MissingColumnError
from report.reader import read_orders
from report.exceptions import InvalidCsvError, ReportError

HEADER = "order_id,date,customer,product,category,quantity,price\n"

ORDERS = [
    Order("1", "2026-12-06", "C1", "P1", "CatA", 2, 100.0),
    Order("2", "2026-12-06", "C2", "P2", "CatB", 1, 50.0),
]


def test_read_valid(tmp_path: Path) -> None:
    f = tmp_path / "ok.csv"
    f.write_text(HEADER + "1,2026-12-06,Cust,Prod,Cat,2,50.0\n", encoding="utf-8")
    assert len(read_orders(str(f))) == 1


def test_read_empty(tmp_path: Path) -> None:
    f = tmp_path / "empty.csv"
    f.write_text("", encoding="utf-8")
    with pytest.raises((InvalidCsvError, MissingColumnError)):
        read_orders(str(f))


def test_read_missing_col(tmp_path: Path) -> None:
    f = tmp_path / "bad_col.csv"
    f.write_text("order_id,date\n1,2026-12-06\n", encoding="utf-8")
    with pytest.raises(MissingColumnError):
        read_orders(str(f))


def test_read_broken_row(tmp_path: Path) -> None:
    f = tmp_path / "bad_row.csv"
    f.write_text(HEADER + "1,2026-12-06,Cust,Prod,Cat,abc,50.0\n", encoding="utf-8")
    with pytest.raises(InvalidCsvError):
        read_orders(str(f))


def test_read_missing_file(tmp_path: Path) -> None:
    with pytest.raises((InvalidCsvError, FileNotFoundError)):
        read_orders(str(tmp_path / "no_such_file.csv"))


def test_read_multiple_rows(tmp_path: Path) -> None:
    f = tmp_path / "two.csv"
    f.write_text(
        HEADER
        + "1,2026-12-06,C1,P1,Cat,1,10.0\n"
        + "2,2026-12-06,C2,P2,Cat,2,20.0\n",
        encoding="utf-8",
    )
    assert len(read_orders(str(f))) == 2
