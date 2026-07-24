# test_pipeline.py
#
# These tests check that the full Pipeline (automation) works correctly.

import pandas as pd
from simple_toolkit.pipeline import Pipeline


def make_test_file(tmp_path):
    file_path = tmp_path / "test_data.csv"
    table = pd.DataFrame({
        "name": ["Amal", "Nimal", "Amal"],
        "email": ["a@x.com", "b@x.com", "a@x.com"],
        "city": ["Colombo", "Kandy", "Colombo"],
        "salary": [50000, -1000, 50000],
    })
    table.to_csv(file_path, index=False)
    return file_path


def test_pipeline_runs_all_steps(tmp_path):
    file_path = make_test_file(tmp_path)
    pipeline = Pipeline(str(file_path))
    result = pipeline.run(
        required_columns=["name", "email"],
        no_negative_columns=["salary"],
        group_by_column="city",
        summary_columns={"salary": "mean"},
    )
    assert result["raw_table"] is not None
    assert result["clean_table"] is not None
    assert result["summary_table"] is not None


def test_pipeline_removes_duplicates(tmp_path):
    file_path = make_test_file(tmp_path)
    pipeline = Pipeline(str(file_path))
    result = pipeline.run()
    # 3 rows in, 1 exact duplicate -> 2 rows out
    assert len(result["clean_table"]) == 2


def test_pipeline_finds_negative_salary_problem(tmp_path):
    file_path = make_test_file(tmp_path)
    pipeline = Pipeline(str(file_path))
    result = pipeline.run(no_negative_columns=["salary"])
    assert len(result["problems_found"]) == 1


def test_pipeline_saves_report(tmp_path):
    file_path = make_test_file(tmp_path)
    output_path = tmp_path / "report.xlsx"
    pipeline = Pipeline(str(file_path))
    result = pipeline.run(save_report_to=str(output_path))
    assert result["report_path"] == str(output_path)
    assert output_path.exists()
