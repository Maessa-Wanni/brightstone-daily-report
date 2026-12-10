import sys
from pathlib import Path

from pytest import MonkeyPatch

from report.cli import main


def _raise_runtime_error(_path: str) -> list[object]:
    raise RuntimeError("x")


def test_cli_codes(tmp_path: Path, monkeypatch: MonkeyPatch) -> None:
    csv_file = tmp_path / "ok.csv"
    csv_file.write_text(
        "order_id,date,customer,product,category,quantity,price\n1,2026-12-06,C,P,Cat,1,50\n",
        encoding="utf-8",
    )
    out = tmp_path / "out.json"
    monkeypatch.setattr(
        sys,
        "argv",
        ["report", "--input", str(csv_file), "--output", str(out), "--format", "json"],
    )
    assert main() == 0 and out.exists()

    monkeypatch.setattr(sys, "argv", ["report", "--input", str(tmp_path / "nope.csv")])
    assert main() == 1

    monkeypatch.setattr("report.cli.read_orders", _raise_runtime_error)
    monkeypatch.setattr(sys, "argv", ["report", "--input", "x.csv"])
    assert main() == 2


def test_cli_markdown_output(tmp_path: Path, monkeypatch: MonkeyPatch) -> None:
    csv_file = tmp_path / "orders.csv"
    csv_file.write_text(
        "order_id,date,customer,product,category,quantity,price\n1,2026-12-06,C1,P1,CatA,2,75.0\n",
        encoding="utf-8",
    )
    out = tmp_path / "report.md"
    monkeypatch.setattr(
        sys,
        "argv",
        [
            "report",
            "--input",
            str(csv_file),
            "--output",
            str(out),
            "--format",
            "markdown",
        ],
    )
    assert main() == 0
    assert "Total Revenue:** 150.0" in out.read_text(encoding="utf-8")
