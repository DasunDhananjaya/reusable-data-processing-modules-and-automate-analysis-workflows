# run_demo.py
#
# This shows the whole workflow running with ONE call.
# Run it like this:  python3 run_demo.py

from simple_toolkit import Pipeline

pipeline = Pipeline("data/candidates.csv")

result = pipeline.run(
    fill_missing={"experience_years": 0, "salary": 0},
    required_columns=["candidate_id", "name", "email", "city"],
    no_negative_columns=["experience_years", "salary"],
    group_by_column="city",
    summary_columns={"salary": "mean", "candidate_id": "count"},
    save_report_to="reports/candidate_report.xlsx",
)

print("Rows before cleaning:", len(result["raw_table"]))
print("Rows after cleaning:", len(result["clean_table"]))

print("\nProblems found:")
if result["problems_found"]:
    for problem in result["problems_found"]:
        print(" -", problem)
else:
    print(" - None, data looks good")

print("\nSummary by city:")
print(result["summary_table"])

print("\nExcel report saved at:", result["report_path"])
