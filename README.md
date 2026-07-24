# simple_toolkit

A simple, reusable Python package that loads, cleans, checks, and
reports on data automatically.

**Sinhala:** මේක simple Python package එකක්. Data load කරලා, clean
කරලා, check කරලා, report එකක් හදලා දෙනවා — automatic ගා.

## What's inside

| File | Class | Job |
|---|---|---|
| `loader.py` | `DataLoader` | Opens the file |
| `cleaner.py` | `DataCleaner` | Removes duplicates and empty cells |
| `checker.py` | `DataChecker` | Finds mistakes (missing columns, negative numbers) |
| `reporter.py` | `ReportMaker` | Saves an Excel file |
| `pipeline.py` | `Pipeline` | Runs all the above steps in one call |

## Install

```bash
pip install -r requirements.txt
pip install -e .
```

## Quick start

```python
from simple_toolkit import Pipeline

pipeline = Pipeline("data/candidates.csv")
result = pipeline.run(
    fill_missing={"salary": 0},
    required_columns=["name", "email"],
    no_negative_columns=["salary"],
    group_by_column="city",
    summary_columns={"salary": "mean"},
    save_report_to="reports/report.xlsx",
)

print(result["problems_found"])
print(result["summary_table"])
```

Or just run the demo:
```bash
python3 run_demo.py
```

## Run tests

```bash
python3 -m pytest tests/ -v
```

Result: **19 / 19 tests passed** (see `test_results.txt`).
