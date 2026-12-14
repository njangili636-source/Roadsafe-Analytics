from flask import Flask, jsonify, render_template, request
import sqlite3
from pathlib import Path
import math

# =====================================
# INITIALIZE FLASK
# =====================================

app = Flask(__name__)

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "Database" / "roadsafe.db"


# =====================================
# DATABASE CONNECTION
# =====================================

def get_db_connection():

    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row

    return conn


# =====================================
# HOME PAGE
# =====================================

@app.route("/")
def home():

    return render_template("index.html")


# =====================================
# DASHBOARD SUMMARY API
# =====================================

@app.route("/api/summary")
def summary():

    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM accidents")
    total_accidents = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(DISTINCT city) FROM accidents")
    total_cities = cursor.fetchone()[0]

    cursor.execute("PRAGMA table_info(accidents)")
    total_columns = len(cursor.fetchall())

    cursor.execute(
        "SELECT DISTINCT year FROM accidents ORDER BY year"
    )

    years = [row[0] for row in cursor.fetchall()]

    conn.close()

    return jsonify({
        "project": "RoadSafe Analytics",
        "total_accidents": total_accidents,
        "total_columns": total_columns,
        "cities": total_cities,
        "years": years
    })


# =====================================
# DATA RECORDS FILTER OPTIONS API
# =====================================

@app.route("/api/filters")
def filters():

    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT DISTINCT city FROM accidents ORDER BY city"
    )

    cities = [row[0] for row in cursor.fetchall()]

    cursor.execute(
        """
        SELECT DISTINCT severity
        FROM accidents
        ORDER BY severity
        """
    )

    severity = [row[0] for row in cursor.fetchall()]

    conn.close()

    return jsonify({
        "cities": cities,
        "severity": severity
    })


# =====================================
# DATA RECORDS API
# SEARCH + FILTER + PAGINATION
# =====================================

@app.route("/api/records")
def records():

    conn = get_db_connection()
    cursor = conn.cursor()

    # Get user filters

    search = request.args.get("search", "").strip()
    city = request.args.get("city", "").strip()
    severity = request.args.get("severity", "").strip()

    page = request.args.get("page", 1, type=int)
    per_page = request.args.get("per_page", 10, type=int)

    page = max(page, 1)

    if per_page not in [10, 25, 50, 100]:
        per_page = 10

    # Build SQL conditions

    conditions = []
    params = []

    if search:

        conditions.append("""
            (
                accident_id LIKE ?
                OR city LIKE ?
                OR road_name LIKE ?
                OR date LIKE ?
            )
        """)

        search_value = f"%{search}%"

        params.extend([
            search_value,
            search_value,
            search_value,
            search_value
        ])

    if city:

        conditions.append("city = ?")
        params.append(city)

    if severity:

        conditions.append("severity = ?")
        params.append(severity)

    where_clause = ""

    if conditions:

        where_clause = "WHERE " + " AND ".join(conditions)

    # Total matching records

    count_query = f"""
        SELECT COUNT(*)
        FROM accidents
        {where_clause}
    """

    cursor.execute(count_query, params)

    total_records = cursor.fetchone()[0]

    total_pages = max(
        1,
        math.ceil(total_records / per_page)
    )

    if page > total_pages:
        page = total_pages

    offset = (page - 1) * per_page

    # Fetch accident records

    records_query = f"""
        SELECT
            accident_id,
            date,
            time,
            city,
            road_name,
            weather_condition,
            severity,
            num_vehicles_involved,
            num_injuries

        FROM accidents

        {where_clause}

        ORDER BY date DESC, time DESC

        LIMIT ? OFFSET ?
    """

    query_params = params + [per_page, offset]

    cursor.execute(records_query, query_params)

    rows = cursor.fetchall()

    data = [dict(row) for row in rows]

    conn.close()

    return jsonify({

        "records": data,

        "pagination": {
            "current_page": page,
            "per_page": per_page,
            "total_records": total_records,
            "total_pages": total_pages
        }

    })

# =====================================
# ACCIDENT INSIGHTS API
# =====================================

@app.route("/api/insights")
def accident_insights():

    conn = get_db_connection()
    cursor = conn.cursor()

    # 1. Highest Accident City
    cursor.execute("""
        SELECT city, COUNT(*)
        FROM accidents
        GROUP BY city
        ORDER BY COUNT(*) DESC
        LIMIT 1
    """)

    highest_city = cursor.fetchone()

    # 2. Most Common Weather
    cursor.execute("""
        SELECT weather_condition, COUNT(*)
        FROM accidents
        GROUP BY weather_condition
        ORDER BY COUNT(*) DESC
        LIMIT 1
    """)

    common_weather = cursor.fetchone()

    # 3. Most Common Severity
    cursor.execute("""
        SELECT severity, COUNT(*)
        FROM accidents
        GROUP BY severity
        ORDER BY COUNT(*) DESC
        LIMIT 1
    """)

    common_severity = cursor.fetchone()

    # 4. Total Injuries
    cursor.execute("""
        SELECT SUM(num_injuries)
        FROM accidents
    """)

    total_injuries = cursor.fetchone()[0]

    # 5. Total Hospitalized
    cursor.execute("""
        SELECT SUM(hospitalized)
        FROM accidents
    """)

    total_hospitalized = cursor.fetchone()[0]

    conn.close()

    return jsonify({

        "highest_city": highest_city[0],
        "city_accidents": highest_city[1],

        "common_weather": common_weather[0],
        "weather_accidents": common_weather[1],

        "common_severity": common_severity[0],
        "severity_count": common_severity[1],

        "total_injuries": total_injuries or 0,
        "total_hospitalized": total_hospitalized or 0

    })

# =====================================
# RUN FLASK APPLICATION
# =====================================

if __name__ == "__main__":

    app.run(debug=True)