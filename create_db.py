import sqlite3
from pathlib import Path

# Get the current project directory
BASE_DIR = Path(__file__).resolve().parent

# Define database directory
DB_DIR = BASE_DIR / "database"

# Create database directory if it doesn't exist
DB_DIR.mkdir(parents=True, exist_ok=True)

# Define database file path
DB_PATH = DB_DIR / "company.db"

# Connect to SQLite database
conn = sqlite3.connect(str(DB_PATH))
conn.execute("PRAGMA foreign_keys = ON")

cursor = conn.cursor()

print(f"Connected to database: {DB_PATH}")

# Create Customers table
cursor.execute("""
CREATE TABLE IF NOT EXISTS customers (
    customer_id INTEGER PRIMARY KEY,
    customer_name TEXT NOT NULL,
    city TEXT,
    email TEXT
)
""")

# Create Products table
cursor.execute("""
CREATE TABLE IF NOT EXISTS products (
    product_id INTEGER PRIMARY KEY,
    product_name TEXT NOT NULL,
    category TEXT,
    price REAL
)
""")

# Create Orders table
cursor.execute("""
CREATE TABLE IF NOT EXISTS orders (
    order_id INTEGER PRIMARY KEY,
    customer_id INTEGER,
    product_id INTEGER,
    quantity INTEGER,
    amount REAL,
    order_date TEXT,
    FOREIGN KEY (customer_id) REFERENCES customers(customer_id),
    FOREIGN KEY (product_id) REFERENCES products(product_id)
)
""")

# Insert sample customers
cursor.executemany("""
INSERT OR IGNORE INTO customers
(customer_id, customer_name, city, email)
VALUES (?, ?, ?, ?)
""", [
    (1, "Rahul Sharma", "Pune", "rahul@gmail.com"),
    (2, "Priya Patil", "Mumbai", "priya@gmail.com"),
    (3, "Amit Deshmukh", "Nashik", "amit@gmail.com"),
    (4, "Sneha Kulkarni", "Pune", "sneha@gmail.com"),
    (5, "Rohit Verma", "Delhi", "rohit@gmail.com")
])

# Insert sample products
cursor.executemany("""
INSERT OR IGNORE INTO products
(product_id, product_name, category, price)
VALUES (?, ?, ?, ?)
""", [
    (1, "Laptop", "Electronics", 55000),
    (2, "Smartphone", "Electronics", 25000),
    (3, "Headphones", "Accessories", 2000),
    (4, "Keyboard", "Accessories", 1500),
    (5, "Monitor", "Electronics", 12000)
])

# Insert sample orders
cursor.executemany("""
INSERT OR IGNORE INTO orders
(order_id, customer_id, product_id, quantity, amount, order_date)
VALUES (?, ?, ?, ?, ?, ?)
""", [
    (1, 1, 1, 1, 55000, "2026-01-10"),
    (2, 2, 2, 2, 50000, "2026-01-12"),
    (3, 3, 3, 3, 6000, "2026-01-15"),
    (4, 1, 4, 2, 3000, "2026-01-18"),
    (5, 4, 5, 1, 12000, "2026-01-20"),
    (6, 5, 2, 1, 25000, "2026-01-22"),
    (7, 2, 1, 1, 55000, "2026-01-25")
])

# Enable foreign key enforcement
conn.execute("PRAGMA foreign_keys = ON")

conn.commit()
conn.close()

print("Database created successfully!")