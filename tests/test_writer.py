import json
from pathlib import Path

import pytest

from report.exceptions import InvalidCsvError
from report.report import ReportSummary
from report.writer import write_json_report, write_markdown_report


def test_writers(tmp_path: Path) -> None:
    summary = ReportSummary(1, 200.0, [("P1", 200.0)], [("C1", 200.0)], {"CatA": 200.0})
    md = tmp_path / "r.md"
    js = tmp_path / "r.json"
    write_markdown_report(summary, str(md))
    write_json_report(summary, str(js))
    assert "Total Revenue:** 200.00" in md.read_text(encoding="utf-8")
    assert json.loads(js.read_text(encoding="utf-8"))["total_orders"] == 1


def test_json_content_matches_summary(tmp_path: Path) -> None:
    summary = ReportSummary(1, 150.0, [("P1", 150.0)], [("C1", 150.0)], {"CatA": 150.0})
    js = tmp_path / "out.json"
    write_json_report(summary, str(js))
    assert json.loads(js.read_text(encoding="utf-8"))["total_revenue"] == "150.00"


def test_writer_bad_path_raises(tmp_path: Path) -> None:
    folder = tmp_path / "dir_as_file"
    folder.mkdir()
    summary = ReportSummary(1, 100.0, [("P1", 100.0)], [("C1", 100.0)], {"CatA": 100.0})
    with pytest.raises(InvalidCsvError):
        write_markdown_report(summary, str(folder))
