from datetime import date
from tabulate import tabulate
import pandas as pd
from .database import category_expense_summary

from .database import (
    insert_transaction,
    get_all_transactions,
    get_monthly_transactions
)


# ---------- ADD ----------
def add_transaction(t_type, category, amount, note):
    today = date.today().isoformat()
    insert_transaction(today, t_type, category, amount, note)
    print("Transaction added!")


# ---------- LIST ----------
def list_transactions():
    data = get_all_transactions()

    if not data:
        print("No transactions found.")
        return

    headers = ["ID", "Date", "Type", "Category", "Amount", "Note"]
    print(tabulate(data, headers=headers, tablefmt="grid"))


# ---------- MONTH SUMMARY ----------
def monthly_summary(month):
    data = get_monthly_transactions(month)

    if not data:
        print("No transactions found for this month.")
        return

    income = sum(row[4] for row in data if row[2] == "income")
    expense = sum(row[4] for row in data if row[2] == "expense")

    print(f"\nMonth: {month}")
    print(f"Total Income : {income}")
    print(f"Total Expense: {expense}")
    print(f"Balance      : {income - expense}")


# ---------- EXPORT ----------
def export_csv(filename="expense_report.csv"):
    data = get_all_transactions()

    if not data:
        print("No data to export.")
        return

    df = pd.DataFrame(data, columns=[
        "ID", "Date", "Type", "Category", "Amount", "Note"
    ])

    df.to_csv(filename, index=False)
    print(f"Exported to {filename}")

def category_stats():
    data = category_expense_summary()

    if not data:
        print("No expense data available.")
        return

    headers = ["Category", "Total Spent"]
    print("\nWhere your money goes:\n")
    print(tabulate(data, headers=headers, tablefmt="fancy_grid"))
