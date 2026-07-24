# test_reporter.py
#
# These tests check that ReportMaker saves Excel files correctly.

import pandas as pd
import pytest
from simple_toolkit.reporter import ReportMaker


def test_save_creates_excel_file(tmp_path):
    report = ReportMaker()
    report.add_sheet("Data", pd.DataFrame({"a": [1, 2]}))

    output_path = tmp_path / "test_report.xlsx"
    report.save(str(output_path))

    assert output_path.exists()


def test_save_without_sheets_gives_error():
    report = ReportMaker()
    with pytest.raises(ValueError):
        report.save("output.xlsx")


def test_multiple_sheets_saved_correctly(tmp_path):
    report = ReportMaker()
    report.add_sheet("Data", pd.DataFrame({"a": [1]}))
    report.add_sheet("Summary", pd.DataFrame({"b": [2]}))

    output_path = tmp_path / "test_report.xlsx"
    report.save(str(output_path))

    excel_file = pd.ExcelFile(output_path)
    assert set(excel_file.sheet_names) == {"Data", "Summary"}
