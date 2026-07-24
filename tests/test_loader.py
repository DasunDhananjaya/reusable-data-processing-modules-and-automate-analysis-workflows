# test_loader.py
#
# These tests check that DataLoader works correctly.

import pandas as pd
import pytest
from simple_toolkit.loader import DataLoader


def test_load_csv_file(tmp_path):
    # Make a small test CSV file
    file_path = tmp_path / "test.csv"
    pd.DataFrame({"name": ["A", "B"]}).to_csv(file_path, index=False)

    # Load it and check it worked
    loader = DataLoader(str(file_path))
    table = loader.load()
    assert len(table) == 2


def test_missing_file_gives_error():
    loader = DataLoader("no_such_file.csv")
    with pytest.raises(FileNotFoundError):
        loader.load()


def test_wrong_file_type_gives_error(tmp_path):
    file_path = tmp_path / "test.txt"
    file_path.write_text("hello")
    loader = DataLoader(str(file_path))
    with pytest.raises(ValueError):
        loader.load()
