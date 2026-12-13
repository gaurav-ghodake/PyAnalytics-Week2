
import csv
import json
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
CSV_FILE = os.path.join(DATA_DIR, "expenses.csv")
JSON_FILE = os.path.join(BASE_DIR, "report.json")


def load_data():
    records = []

    os.makedirs(DATA_DIR, exist_ok=True)

    if not os.path.exists(CSV_FILE):
        return records

    with open(CSV_FILE, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            if not row or not any(
                str(value or "").strip() for value in row.values()
            ):
                continue

            records.append(row)

    return records


def save_expense(expense):
    file_exists = os.path.exists(CSV_FILE)
    needs_header = (
        not file_exists or os.path.getsize(CSV_FILE) == 0
    )

    with open(CSV_FILE, "a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        if needs_header:
            writer.writerow([
                "date", "category", "description", "amount"
            ])

        writer.writerow([
            expense.date,
            expense.category,
            expense.description,
            expense.amount
        ])


def export_report(totals):
    with open(JSON_FILE, "w", encoding="utf-8") as file:
        json.dump(totals, file, indent=4)
