# reporter.py
#
# This file has ONE job: save table(s) into one Excel file
# so we can send it to someone (like a manager).

import pandas as pd
import os


class ReportMaker:
    """
    This class builds an Excel file with one or more sheets.

    How to use:
        report = ReportMaker()
        report.add_sheet("Clean Data", clean_table)
        report.add_sheet("Summary", summary_table)
        report.save("reports/my_report.xlsx")
    """

    def __init__(self):
        # We store each sheet here as {sheet_name: table}
        self.sheets = {}

    def add_sheet(self, sheet_name, table):
        # Excel does not allow sheet names longer than 31 letters.
        short_name = sheet_name[:31]
        self.sheets[short_name] = table
        return self

    def save(self, output_path):
        if len(self.sheets) == 0:
            raise ValueError("No sheets added yet. Use add_sheet() first.")

        # Make sure the folder exists before saving.
        folder = os.path.dirname(output_path)
        if folder and not os.path.exists(folder):
            os.makedirs(folder)

        # Write every sheet into ONE Excel file.
        with pd.ExcelWriter(output_path, engine="openpyxl") as writer:
            for sheet_name, table in self.sheets.items():
                table.to_excel(writer, sheet_name=sheet_name, index=False)

        return output_path
