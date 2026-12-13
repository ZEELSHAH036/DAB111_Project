import os
import sqlite3
import pandas as pd

base_dir = os.path.dirname(os.path.abspath(__file__))
clean_csv_path = os.path.join(base_dir, "..", "data processing", "cleaned_customers.csv")
db_path = os.path.join(base_dir, "customers.db")

df = pd.read_csv(clean_csv_path)

conn = sqlite3.connect(db_path)
cursor = conn.cursor()

cursor.execute("DROP TABLE IF EXISTS customers")
cursor.execute("""
    CREATE TABLE customers (
        CustomerID INTEGER PRIMARY KEY,
        Gender TEXT NOT NULL,
        Age INTEGER NOT NULL,
        Annual_Income INTEGER NOT NULL,
        Spending_Score INTEGER NOT NULL
    )
""")

records = df[["CustomerID", "Gender", "Age", "Annual_Income", "Spending_Score"]].values.tolist()
cursor.executemany("""
    INSERT INTO customers (CustomerID, Gender, Age, Annual_Income, Spending_Score)
    VALUES (?, ?, ?, ?, ?)
""", records)

conn.commit()
conn.close()
print("SQLite database and table created successfully.")