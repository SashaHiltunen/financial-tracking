import sqlite3
import pandas as pd


def create_database():

    with sqlite3.connect("expenses.db") as conn:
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

def get_information():
    with sqlite3.connect("expenses.db") as conn:
        
        info = conn.execute("SELECT * FROM transactions")
        return info.fetchall()
        


def add_information(date, description, category, amount, type):

    with sqlite3.connect("expenses.db") as conn:
        conn.execute("""
            INSERT INTO transactions
            (date, description, category, amount, type)
            VALUES (?, ?, ?, ?, ?)
        """, (date, description, category, amount, type))

def update_information(id, date, description, category, amount, type):
    with sqlite3.connect("expenses.db") as conn:
        conn.execute("""
            UPDATE transactions
            SET date = ?, description = ?, category = ?,
                amount = ?, type = ?
            WHERE id = ?
        """, (date, description, category, amount,
              type, id))

def delete_information(id):
    with sqlite3.connect("expenses.db") as conn:
        conn.execute("""
            DELETE FROM transactions WHERE id = ?
        """, (id,))

    

if __name__ == "__main__":
    create_database()