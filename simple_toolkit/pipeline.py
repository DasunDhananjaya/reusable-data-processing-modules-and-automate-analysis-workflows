# pipeline.py
#
# This file has ONE job: run all the steps together automatically.
# Steps: Load -> Clean -> Check -> Group/Summarize -> Save Report
#
# This is the "automation" part. Instead of calling each class one by
# one every time, we call ONE method and it does everything.

from .loader import DataLoader
from .cleaner import DataCleaner
from .checker import DataChecker
from .reporter import ReportMaker


class Pipeline:
    """
    This class runs the full workflow automatically.

    How to use:
        pipeline = Pipeline("data/candidates.csv")
        result = pipeline.run(
            fill_missing={"experience_years": 0},
            required_columns=["name", "email"],
            no_negative_columns=["salary"],
            group_by_column="city",
            summary_columns={"salary": "mean"},
            save_report_to="reports/report.xlsx",
        )
    """

    def __init__(self, file_path):
        self.file_path = file_path

    def run(self, fill_missing=None, required_columns=None,
            no_negative_columns=None, group_by_column=None,
            summary_columns=None, save_report_to=None):

        # STEP 1: Load the file
        loader = DataLoader(self.file_path)
        raw_table = loader.load()

        # STEP 2: Clean the data
        cleaner = DataCleaner(raw_table)
        cleaner.remove_duplicates()
        if fill_missing:
            cleaner.fill_missing(fill_missing)
        clean_table = cleaner.get_table()

        # STEP 3: Check the data for mistakes
        checker = DataChecker(clean_table)
        problems = []
        if required_columns:
            problems += checker.check_required_columns(required_columns)
        if no_negative_columns:
            problems += checker.check_no_negative_numbers(no_negative_columns)

        # STEP 4: Make a summary table (optional)
        summary_table = None
        if group_by_column and summary_columns:
            summary_table = clean_table.groupby(group_by_column).agg(summary_columns).reset_index()

        # STEP 5: Save an Excel report (optional)
        report_path = None
        if save_report_to:
            report = ReportMaker()
            report.add_sheet("Clean Data", clean_table)
            if summary_table is not None:
                report.add_sheet("Summary", summary_table)
            report_path = report.save(save_report_to)

        # Return everything as a simple dictionary
        return {
            "raw_table": raw_table,
            "clean_table": clean_table,
            "problems_found": problems,
            "summary_table": summary_table,
            "report_path": report_path,
        }
