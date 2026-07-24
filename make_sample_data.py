# make_sample_data.py
#
# This script creates a fake data file (candidates.csv) so we can
# test the toolkit without real company data.

import random
import pandas as pd

random.seed(1)

names = ["Amal", "Nimal", "Kasun", "Dilani", None, "Ruwan", "Sanduni", "Tharaka"]
cities = ["Colombo", "Kandy", "Galle", "Panadura", None]

rows = []
for i in range(30):
    rows.append({
        "candidate_id": f"C{100 + i}",
        "name": random.choice(names),
        "email": f"person{i}@mail.com" if random.random() > 0.1 else None,
        "city": random.choice(cities),
        "experience_years": random.choice([0, 1, 2, 3, 5, None, -1]),
        "salary": random.choice([40000, 60000, 80000, None, -2000]),
    })

table = pd.DataFrame(rows)

# Add a few duplicate rows on purpose, so we can test cleaning.
table = pd.concat([table, table.iloc[[1, 4]]], ignore_index=True)

table.to_csv("candidates.csv", index=False)
print(f"Sample file created: candidates.csv ({len(table)} rows)")
