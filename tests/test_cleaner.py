# test_cleaner.py
#
# These tests check that DataCleaner works correctly.

import pandas as pd
from simple_toolkit.cleaner import DataCleaner


def test_remove_duplicates():
    table = pd.DataFrame({"a": [1, 1, 2]})
    cleaner = DataCleaner(table)
    result = cleaner.remove_duplicates()
    assert len(result) == 2


def test_fill_missing():
    table = pd.DataFrame({"age": [10, None]})
    cleaner = DataCleaner(table)
    result = cleaner.fill_missing({"age": 0})
    assert result["age"].isna().sum() == 0


def test_remove_missing_rows():
    table = pd.DataFrame({"name": ["A", None]})
    cleaner = DataCleaner(table)
    result = cleaner.remove_missing_rows(["name"])
    assert len(result) == 1


def test_clean_text_spaces():
    table = pd.DataFrame({"name": [" Amal "]})
    cleaner = DataCleaner(table)
    result = cleaner.clean_text_spaces(["name"])
    assert result["name"].iloc[0] == "Amal"


def test_original_table_not_changed():
    table = pd.DataFrame({"a": [1, 1]})
    original = table.copy()
    DataCleaner(table).remove_duplicates()
    pd.testing.assert_frame_equal(table, original)
