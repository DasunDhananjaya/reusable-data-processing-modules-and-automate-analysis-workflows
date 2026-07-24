# loader.py
#
# This file has ONE job: open a file and turn it into a table (DataFrame).
# We support 3 file types: CSV, Excel, JSON.

import pandas as pd
import os


class DataLoader:
    """
    This class loads a file (CSV, Excel, or JSON) into a table.

    How to use:
        loader = DataLoader("data/candidates.csv")
        table = loader.load()
    """

    def __init__(self, file_path):
        # Just remember the file path for now. We don't load yet.
        self.file_path = file_path

    def load(self):
        # Step 1: Check the file actually exists.
        if not os.path.exists(self.file_path):
            raise FileNotFoundError(f"Cannot find file: {self.file_path}")

        # Step 2: Look at the file ending (.csv, .xlsx, .json) and use
        # the right pandas function to read it.
        if self.file_path.endswith(".csv"):
            table = pd.read_csv(self.file_path)
        elif self.file_path.endswith(".xlsx") or self.file_path.endswith(".xls"):
            table = pd.read_excel(self.file_path)
        elif self.file_path.endswith(".json"):
            table = pd.read_json(self.file_path)
        else:
            raise ValueError("File type not supported. Use CSV, Excel, or JSON.")

        # Step 3: Return the table so the caller can use it.
        return table
