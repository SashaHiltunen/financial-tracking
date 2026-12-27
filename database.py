
import sqlite3
from contextlib import closing

DB_NAME = "expenses.db"


def create_database(db_path: str = DB_NAME):
    """Create the transactions table if it does not exist."""

    with closing(sqlite3.connect(db_path)) as conn:
        with conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS transactions (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    date TEXT NOT NULL,
                    description TEXT NOT NULL,
                    category TEXT NOT NULL,
                    amount REAL NOT NULL,
                    type TEXT NOT NULL
                )
            """)


def get_information(db_path: str = DB_NAME) -> list:
    """Retrieve all transactions, ordered by date."""

    with closing(sqlite3.connect(db_path)) as conn:
        cursor = conn.execute("""
            SELECT * FROM transactions
            ORDER BY date DESC, id DESC
        """)
        return cursor.fetchall()


def add_information(
    date: str,
    description: str,
    category: str,
    amount: float,
    transaction_type: str,
    db_path: str = DB_NAME
):
    """Add a new transaction to the database."""

    with closing(sqlite3.connect(db_path)) as conn:
        with conn:
            conn.execute("""
                INSERT INTO transactions
                (date, description, category, amount, type)
                VALUES (?, ?, ?, ?, ?)
            """, (date, description, category,
                  amount, transaction_type))


def update_information(
    transaction_id: int,
    date: str,
    description: str,
    category: str,
    amount: float,
    transaction_type: str,
    db_path: str = DB_NAME
):
    """Update an existing transaction."""

    with closing(sqlite3.connect(db_path)) as conn:
        with conn:
            conn.execute("""
                UPDATE transactions
                SET date = ?, description = ?, category = ?,
                    amount = ?, type = ?
                WHERE id = ?
            """, (date, description, category, amount,
                  transaction_type, transaction_id))


def delete_information(
    transaction_id: int,
    db_path: str = DB_NAME
):
    """Delete a transaction by its ID."""

    with closing(sqlite3.connect(db_path)) as conn:
        with conn:
            conn.execute("""
                DELETE FROM transactions WHERE id = ?
            """, (transaction_id,))


if __name__ == "__main__":
    create_database()
