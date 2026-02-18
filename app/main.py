import argparse


from app.commands import (
    add_transaction,
    list_transactions,
    monthly_summary,
    export_csv,
    category_stats
)


def main():
    parser = argparse.ArgumentParser(prog="expense", description="Expense Tracker CLI")

    sub = parser.add_subparsers(dest="command")

    # -------- ADD --------
    add_cmd = sub.add_parser("add", help="Add income or expense")
    add_cmd.add_argument("--type", required=True, choices=["income", "expense"])
    add_cmd.add_argument("--category", required=True)
    add_cmd.add_argument("--amount", required=True, type=float)
    add_cmd.add_argument("--note", default="")

    # -------- LIST --------
    sub.add_parser("list", help="Show all transactions")

    # -------- MONTH SUMMARY --------
    month_cmd = sub.add_parser("month", help="Monthly summary")
    month_cmd.add_argument("month")  # format YYYY-MM

    # -------- EXPORT --------
    export_cmd = sub.add_parser("export", help="Export to CSV")
    export_cmd.add_argument("--file", default="expense_report.csv")

    # -------- STATS --------
    sub.add_parser("stats", help="Category expense breakdown")

    args = parser.parse_args()

    # ================= HANDLERS =================
    if args.command == "add":
        add_transaction(args.type, args.category, args.amount, args.note)

    elif args.command == "list":
        list_transactions()

    elif args.command == "month":
        monthly_summary(args.month)

    elif args.command == "export":
        export_csv(args.file)

    elif args.command == "stats":
        category_stats()

    else:
        parser.print_help()


if __name__ == "__main__":
    main()
