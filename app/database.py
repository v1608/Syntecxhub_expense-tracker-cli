import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent.parent / "data" / "expenses.db"


def get_connection():
    DB_PATH.parent.mkdir(exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    create_table(conn)
    return conn


def create_table(conn):
    conn.execute("""
        CREATE TABLE IF NOT EXISTS transactions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT,
            type TEXT,
            category TEXT,
            amount REAL,
            note TEXT
        )
    """)
    conn.commit()


def insert_transaction(date, t_type, category, amount, note):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        INSERT INTO transactions (date, type, category, amount, note)
        VALUES (?, ?, ?, ?, ?)
    """, (date, t_type, category, amount, note))

    conn.commit()
    conn.close()


def get_all_transactions():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("SELECT * FROM transactions")
    rows = cur.fetchall()

    conn.close()
    return rows


def get_monthly_transactions(month):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("SELECT * FROM transactions WHERE date LIKE ?", (f"{month}%",))
    rows = cur.fetchall()

def category_expense_summary():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT category, SUM(amount)
        FROM transactions
        WHERE type='expense'
        GROUP BY category
        ORDER BY SUM(amount) DESC
    """)
    data = cur.fetchall()
    conn.close()
    return data
