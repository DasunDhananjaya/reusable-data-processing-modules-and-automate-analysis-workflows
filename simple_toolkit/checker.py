# checker.py
#
# This file has ONE job: check the data for mistakes BEFORE we use it.
# Example checks: are important columns missing? are there negative numbers
# where there should not be?

class DataChecker:
    """
    This class checks a table for common mistakes.

    How to use:
        checker = DataChecker(table)
        problems = checker.check_required_columns(["name", "email"])
        problems += checker.check_no_negative_numbers(["salary"])
        if len(problems) == 0:
            print("Data looks OK")
        else:
            print(problems)
    """

    def __init__(self, table):
        self.table = table

    def check_required_columns(self, column_names):
        # This checks that each column in column_names actually exists.
        problems = []
        for col in column_names:
            if col not in self.table.columns:
                problems.append(f"Missing column: {col}")
        return problems

    def check_no_negative_numbers(self, column_names):
        # This checks that a number column does not have negative values.
        # Example: salary should never be negative.
        problems = []
        for col in column_names:
            if col in self.table.columns:
                count_negative = (self.table[col] < 0).sum()
                if count_negative > 0:
                    problems.append(f"Column '{col}' has {count_negative} negative value(s)")
        return problems

    def check_no_empty_cells(self, column_names):
        # This checks that a column does not have empty (missing) cells.
        problems = []
        for col in column_names:
            if col in self.table.columns:
                count_empty = self.table[col].isna().sum()
                if count_empty > 0:
                    problems.append(f"Column '{col}' has {count_empty} empty cell(s)")
        return problems
