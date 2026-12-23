"""Run with Python 3.10+ and the published index.csv in the same folder."""
from pathlib import Path
import csv
from statistics import median

def analyse(path):
    with open(path, encoding="utf-8", newline="") as stream:
        rows = list(csv.DictReader(stream))
    assert len(rows) == len({row["id"] for row in rows}) == 90
    for industry in sorted({r["industry"] for r in rows}):
        group = [r for r in rows if r["industry"] == industry]
        assert len(group) == 10
        scores = [float(r["index"]) for r in group]
        # Stress test: lower data readiness by one point, floored at 1.
        stressed = [float(r["index"]) - (7.5 if int(r["Data readiness"]) > 1 else 0) for r in group]
        print(f"{industry}: median {median(scores):g}, lower readiness {median(stressed):g}")
    print("Workflows with high regulatory exposure and above-median catalog score")
    threshold = median(float(r["index"]) for r in rows)
    for r in rows:
        if int(r["Regulatory risk"]) == 3 and float(r["index"]) > threshold:
            print(r["id"], r["kpi"], r["source_url"])

if __name__ == "__main__":
    analyse(Path(__file__).with_name("index.csv"))
