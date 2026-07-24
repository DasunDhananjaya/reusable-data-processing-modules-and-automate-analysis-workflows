# cleaner.py
#
# This file has ONE job: clean messy data.
# Cleaning means: remove duplicate rows, fill in missing values,
# and remove extra spaces from text.

import pandas as pd


class DataCleaner:
    """
    This class cleans a table (DataFrame).

    How to use:
        cleaner = DataCleaner(table)
        clean_table = cleaner.remove_duplicates()
        clean_table = cleaner.fill_missing({"age": 0})
    """

    def __init__(self, table):
        # We make a copy so we do not change the original table by mistake.
        self.table = table.copy()

    def remove_duplicates(self):
        # This removes rows that are exact copies of each other.
        self.table = self.table.drop_duplicates()
        return self.table

    def fill_missing(self, fill_values):
        # fill_values is a dictionary, example: {"age": 0, "city": "Unknown"}
        # This replaces empty (missing) cells with the value we choose.
        self.table = self.table.fillna(fill_values)
        return self.table

    def remove_missing_rows(self, columns):
        # This deletes rows where the given columns are empty.
        self.table = self.table.dropna(subset=columns)
        return self.table

    def clean_text_spaces(self, columns):
        # This removes extra spaces at the start/end of text columns.
        # Example: "  John  " becomes "John"
        for col in columns:
            self.table[col] = self.table[col].astype(str).str.strip()
        return self.table

    def get_table(self):
        # This just returns the current table after cleaning.
        return self.table
