import sqlite3

conn = sqlite3.connect("demo.db")
cursor = conn.cursor()

# ---- customers ----
cursor.execute("""
CREATE TABLE customers (
    "Customer Index" INTEGER PRIMARY KEY,
    "Customer Names" TEXT
)
""")

customers = [
    (1, "Geiss Company"),
    (2, "Alpha Corp"),
    (3, "Beta Retail"),
]
cursor.executemany("INSERT INTO customers VALUES (?, ?)", customers)

# ---- products ----
cursor.execute("""
CREATE TABLE products (
    "Product Name" TEXT,
    "2017 Budgets" INTEGER
)
""")

products = [
    ("Product 12", 50000),
    ("Product 9", 32000),
    ("Product 4", 15000),
]
cursor.executemany("INSERT INTO products VALUES (?, ?)", products)

# ---- sales_order ----
cursor.execute("""
CREATE TABLE sales_order (
    "Customer Name Index" INTEGER,
    "Line Total" INTEGER
)
""")

orders = [
    (1, 1200),
    (1, 800),
    (2, 400),
    (3, 150),
]
cursor.executemany("INSERT INTO sales_order VALUES (?, ?)", orders)

conn.commit()
conn.close()

print("demo.db created successfully")
