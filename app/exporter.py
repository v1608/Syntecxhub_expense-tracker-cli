import pandas as pd
from .database import connect


def export_csv(filename="expense_report.csv"):
    conn = connect()
    df = pd.read_sql_query("SELECT * FROM transactions", conn)
    conn.close()

    df.to_csv(filename, index=False)
    print(f"Exported to {filename}")
