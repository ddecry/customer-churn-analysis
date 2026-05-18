import csv
from pathlib import Path

base = Path(__file__).resolve().parents[1]
rows = list(csv.DictReader((base / "data" / "customers.csv").open(encoding="utf-8")))

def score(row):
    value = 0
    value += int(row["support_tickets_90d"]) * 9
    value += int(row["late_payments"]) * 14
    value += (30 - int(row["login_days_30d"])) * 2.2
    value += (10 - int(row["nps"])) * 5.5
    value += 18 if row["plan"] == "Basic" else 7 if row["plan"] == "Pro" else 0
    value += max(0, 12 - int(row["tenure_months"])) * 1.4
    return min(100, round(value, 1))

threshold = 85
tp = fp = tn = fn = 0
for row in rows:
    predicted = score(row) >= threshold
    actual = row["churn"] == "1"
    tp += predicted and actual
    fp += predicted and not actual
    tn += (not predicted) and not actual
    fn += (not predicted) and actual

precision = tp / (tp + fp)
recall = tp / (tp + fn)
print({"precision": round(precision, 3), "recall": round(recall, 3), "tp": tp, "fp": fp, "tn": tn, "fn": fn})
