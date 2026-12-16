import sqlite3
import os

def test_database_exists():
    assert os.path.exists("company.db")

def test_database_tables():
    conn = sqlite3.connect("company.db")
    cursor = conn.cursor()

    cursor.execute(
        "SELECT name FROM sqlite_master WHERE type='table'"
    )

    tables = [row[0] for row in cursor.fetchall()]

    conn.close()

    assert "customers" in tables
    assert "products" in tables
    assert "orders" in tables
