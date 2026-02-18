from .database import connect
from .models import Transaction


def add_transaction(tx: Transaction):
    conn = connect()
    cur = conn.cursor()

    cur.execute("""
        INSERT INTO transactions(date, type, category, amount, note)
        VALUES (?, ?, ?, ?, ?)
    """, (tx.date, tx.type, tx.category, tx.amount, tx.note))

    conn.commit()
    conn.close()


def get_all():
    conn = connect()
    cur = conn.cursor()
    rows = cur.execute("SELECT * FROM transactions").fetchall()
    conn.close()
    return rows


def monthly_summary(month):
    conn = connect()
    cur = conn.cursor()

    rows = cur.execute("""
        SELECT type, SUM(amount)
        FROM transactions
        WHERE substr(date, 1, 7) = ?
        GROUP BY type
    """, (month,)).fetchall()

def category_summary():
    conn = connect()
    cur = conn.cursor()

    rows = cur.execute("""
        SELECT category, SUM(amount)
        FROM transactions
        WHERE type='expense'
        GROUP BY category
        ORDER BY SUM(amount) DESC
    """).fetchall()


    conn.close()
    return rows
