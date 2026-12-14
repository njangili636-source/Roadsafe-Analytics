import pandas as pd
from pathlib import Path

# Project folder path
BASE_DIR = Path(__file__).resolve().parent.parent

# Dataset paths
RAW_PATH = BASE_DIR / "Data" / "Raw" / "RoadSafe_Traffic_Accidents_.csv"
CLEAN_PATH = BASE_DIR / "Data" / "Cleaned" / "cleaned_accidents.csv"

# Load raw dataset
df = pd.read_csv(RAW_PATH)

print("========== BEFORE CLEANING ==========")
print("Rows:", len(df))
print("Columns:", len(df.columns))
print("Exact duplicate rows:", df.duplicated().sum())

# 1. Remove exact duplicate rows
before = len(df)
df = df.drop_duplicates()
duplicates_removed = before - len(df)

print("\nExact duplicates removed:", duplicates_removed)

# 2. Check duplicate accident IDs
duplicate_ids = df["accident_id"].duplicated().sum()

print("Duplicate accident IDs remaining:", duplicate_ids)

if duplicate_ids > 0:
    print("WARNING: Some accident IDs still have multiple records.")
    print(df[df["accident_id"].duplicated(keep=False)]["accident_id"].head(10).tolist())

# 3. Standardize binary columns
binary_columns = [
    "traffic_signal_present",
    "alcohol_involved",
    "speeding_involved",
    "mobile_phone_involved",
    "police_report_filed",
    "hospitalized"
]

binary_mapping = {
    "1": 1,
    "true": 1,
    "yes": 1,
    "y": 1,
    "0": 0,
    "false": 0,
    "no": 0,
    "n": 0
}

for column in binary_columns:
    values = df[column].astype(str).str.strip().str.lower()
    converted = values.map(binary_mapping)

    if converted.isna().any():
        unknown_values = values[converted.isna()].unique()
        raise ValueError(
            f"Unexpected values in {column}: {unknown_values}"
        )

    df[column] = converted.astype(int)

# 4. Standardize severity
df["severity"] = (
    df["severity"]
    .astype(str)
    .str.strip()
    .str.lower()
    .replace({
        "low": "Low",
        "medium": "Medium",
        "med": "Medium",
        "high": "High",
        "critical": "Critical"
    })
)

# 5. Standardize driver gender
df["driver_gender"] = (
    df["driver_gender"]
    .astype("string")
    .str.strip()
    .str.lower()
    .replace({
        "male": "Male",
        "m": "Male",
        "female": "Female",
        "f": "Female",
        "unknown": "Unknown"
    })
)

df["driver_gender"] = df["driver_gender"].fillna("Unknown")

# 6. Handle missing categorical values
missing_columns = [
    "weather_condition",
    "road_surface_condition",
    "driver_age_group"
]

for column in missing_columns:
    df[column] = df[column].fillna("Unknown")

# 7. Handle missing remarks
df["remarks"] = df["remarks"].fillna("No remark provided")

# 8. Clean temperature values
df["temperature_c"] = (
    df["temperature_c"]
    .astype("string")
    .str.strip()
    .str.replace(r"[cC]\s*$", "", regex=True)
)

df["temperature_c"] = pd.to_numeric(
    df["temperature_c"],
    errors="coerce"
)

# 9. Convert mixed date formats correctly

from datetime import datetime

def clean_date(row):

    date_value = str(row["date"]).strip()

    formats = [
        "%Y-%m-%d",
        "%d-%m-%Y",
        "%m-%d-%Y",
        "%d/%m/%Y",
        "%m/%d/%Y"
    ]

    expected_year = int(row["year"])
    expected_month = int(row["month"])

    for fmt in formats:

        try:
            parsed_date = datetime.strptime(date_value, fmt)

            if (
                parsed_date.year == expected_year
                and parsed_date.month == expected_month
            ):
                return parsed_date

        except ValueError:
            continue

    return pd.NaT


df["date"] = df.apply(clean_date, axis=1)

# 10. Standardize city names

city_mapping = {
    "delhi": "Delhi",
    "new delhi": "Delhi",
    "mumbai": "Mumbai",
    "bengaluru": "Bengaluru",
    "banglore": "Bengaluru",
    "bangalore": "Bengaluru",
    "ahmedabad": "Ahmedabad",
    "ahemdabad": "Ahmedabad",
    "surat": "Surat"
}

df["city"] = (
    df["city"]
    .astype(str)
    .str.strip()
    .str.lower()
    .map(city_mapping)
    .fillna(df["city"].astype(str).str.strip().str.title())
)

# 11. Save cleaned dataset
CLEAN_PATH.parent.mkdir(parents=True, exist_ok=True)

df.to_csv(CLEAN_PATH, index=False)

# 11. Display cleaning report
print("\n========== AFTER CLEANING ==========")
print("Rows:", len(df))
print("Columns:", len(df.columns))
print("Exact duplicate rows:", df.duplicated().sum())

print("\nMissing values after cleaning:")
print(df.isnull().sum()[df.isnull().sum() > 0])

print("\nSeverity categories:")
print(df["severity"].value_counts())

print("\nGender categories:")
print(df["driver_gender"].value_counts())

print("\nBinary column values:")
for column in binary_columns:
    print(column, ":", sorted(df[column].unique()))

print("\nCleaned dataset saved successfully!")
print(CLEAN_PATH)