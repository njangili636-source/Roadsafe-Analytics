import pandas as pd
import sqlite3
from pathlib import Path

# Project folder path
BASE_DIR = Path(__file__).resolve().parent.parent

# File paths
CSV_PATH = BASE_DIR / "Data" / "Cleaned" / "cleaned_accidents_final.csv"
DB_PATH = BASE_DIR / "Database" / "roadsafe.db"

# Read final validated dataset
df = pd.read_csv(CSV_PATH)

# Connect to SQLite database
conn = sqlite3.connect(DB_PATH)

# Store dataset in database
df.to_sql("accidents", conn, if_exists="replace", index=False)

# Verify database
cursor = conn.cursor()

cursor.execute("SELECT COUNT(*) FROM accidents")
total_records = cursor.fetchone()[0]

cursor.execute("PRAGMA table_info(accidents)")
total_columns = len(cursor.fetchall())

# Display results
print("================================")
print("ROADSAFE DATABASE CREATED")
print("================================")

print("Total Records:", total_records)
print("Total Columns:", total_columns)

print("\nFirst 5 Records:")
cursor.execute("SELECT * FROM accidents LIMIT 5")

for row in cursor.fetchall():
    print(row)

print("\nDatabase Location:")
print(DB_PATH)

conn.close()

print("\nDatabase creation completed successfully!")