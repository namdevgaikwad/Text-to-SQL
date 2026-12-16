```python
import sqlite3
from pathlib import Path

# Get project root directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Correct database location
DB_PATH = BASE_DIR / "database" / "company.db"


def test_database_exists():
    assert DB_PATH.exists(), "Database file does not exist"


def test_database_tables():

    conn = sqlite3.connect(str(DB_PATH))
    cursor = conn.cursor()

    cursor.execute(
        "SELECT name FROM sqlite_master WHERE type='table'"
    )

    tables = [row[0] for row in cursor.fetchall()]

    conn.close()

    assert "customers" in tables
    assert "products" in tables
    assert "orders" in tables
```
