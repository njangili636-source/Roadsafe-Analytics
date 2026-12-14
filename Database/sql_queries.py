import sqlite3
from pathlib import Path

# Database path
BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "Database" / "roadsafe.db"

# Connect to database
conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

print("======================================")
print("       ROADSAFE SQL ANALYSIS")
print("======================================")


# QUERY 1: Total number of accidents
print("\n1. TOTAL NUMBER OF ACCIDENTS")

cursor.execute("""
SELECT COUNT(*)
FROM accidents
""")

print("Total Accidents:", cursor.fetchone()[0])


# QUERY 2: City-wise accident count
print("\n2. CITY-WISE ACCIDENT COUNT")

cursor.execute("""
SELECT city, COUNT(*) AS total_accidents
FROM accidents
GROUP BY city
ORDER BY total_accidents DESC
""")

for row in cursor.fetchall():
    print(row)


# QUERY 3: Severity-wise accident count
print("\n3. SEVERITY-WISE ACCIDENT COUNT")

cursor.execute("""
SELECT severity, COUNT(*) AS total_accidents
FROM accidents
GROUP BY severity
ORDER BY total_accidents DESC
""")

for row in cursor.fetchall():
    print(row)


# QUERY 4: Year-wise accident count
print("\n4. YEAR-WISE ACCIDENT COUNT")

cursor.execute("""
SELECT year, COUNT(*) AS total_accidents
FROM accidents
GROUP BY year
ORDER BY year
""")

for row in cursor.fetchall():
    print(row)


# QUERY 5: Weather-wise accident count
print("\n5. WEATHER-WISE ACCIDENT COUNT")

cursor.execute("""
SELECT weather_condition, COUNT(*) AS total_accidents
FROM accidents
GROUP BY weather_condition
ORDER BY total_accidents DESC
""")

for row in cursor.fetchall():
    print(row)


# QUERY 6: Top 10 accident-prone cities
print("\n6. TOP 10 ACCIDENT-PRONE CITIES")

cursor.execute("""
SELECT city, COUNT(*) AS total_accidents
FROM accidents
GROUP BY city
ORDER BY total_accidents DESC
LIMIT 10
""")

for row in cursor.fetchall():
    print(row)


# Close database connection
conn.close()

print("\n======================================")
print("       SQL ANALYSIS COMPLETED")
print("======================================")