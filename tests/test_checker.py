# test_checker.py
#
# These tests check that DataChecker finds mistakes correctly.

import pandas as pd
from simple_toolkit.checker import DataChecker


def test_check_required_columns_finds_missing_column():
    table = pd.DataFrame({"name": ["A"]})
    checker = DataChecker(table)
    problems = checker.check_required_columns(["name", "email"])
    assert len(problems) == 1
    assert "email" in problems[0]


def test_check_required_columns_no_problem_when_all_present():
    table = pd.DataFrame({"name": ["A"], "email": ["a@x.com"]})
    checker = DataChecker(table)
    problems = checker.check_required_columns(["name", "email"])
    assert len(problems) == 0


def test_check_no_negative_numbers_finds_negative():
    table = pd.DataFrame({"salary": [100, -50]})
    checker = DataChecker(table)
    problems = checker.check_no_negative_numbers(["salary"])
    assert len(problems) == 1


def test_check_no_empty_cells_finds_empty():
    table = pd.DataFrame({"email": ["a@x.com", None]})
    checker = DataChecker(table)
    problems = checker.check_no_empty_cells(["email"])
    assert len(problems) == 1
