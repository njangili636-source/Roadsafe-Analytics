import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

DATASET_PATH = BASE_DIR / "Data" / "Cleaned" / "cleaned_accidents_final.csv"

# Load final cleaned dataset
df = pd.read_csv(DATASET_PATH)

print("========== FINAL DATA VALIDATION ==========")

# 1. Dataset information
print("\n1. Dataset Shape:")
print("Rows:", df.shape[0])
print("Columns:", df.shape[1])

# 2. Duplicate check
print("\n2. Duplicate Rows:")
duplicate_rows = df.duplicated().sum()
print(duplicate_rows)

print("\nDuplicate Accident IDs:")
duplicate_ids = df["accident_id"].duplicated().sum()
print(duplicate_ids)

# 3. Missing values
print("\n3. Missing Values:")
missing_values = df.isnull().sum()
print(missing_values[missing_values > 0])

# 4. Data types
print("\n4. Data Types:")
print(df.dtypes)

# 5. Severity check
print("\n5. Severity Categories:")
print(df["severity"].value_counts())

# 6. Gender check
print("\n6. Gender Categories:")
print(df["driver_gender"].value_counts())

# 7. Binary values check
binary_columns = [
    "traffic_signal_present",
    "alcohol_involved",
    "speeding_involved",
    "mobile_phone_involved",
    "police_report_filed",
    "hospitalized"
]

print("\n7. Binary Column Validation:")

invalid_binary = 0

for column in binary_columns:
    values = sorted(df[column].dropna().unique())
    print(column, ":", values)

    if not set(values).issubset({0, 1}):
        invalid_binary += 1

# 8. Date validation
print("\n8. Date Validation:")

df["date"] = pd.to_datetime(df["date"], errors="coerce")

invalid_dates = df["date"].isna().sum()

print("Invalid or Missing Dates:", invalid_dates)

# 9. Speed limit validation
print("\n9. Speed Limit Validation:")

negative_speeds = (df["speed_limit_kmh"] < 0).sum()

print("Negative Speed Limits:", negative_speeds)
print("Minimum Speed Limit:", df["speed_limit_kmh"].min())
print("Maximum Speed Limit:", df["speed_limit_kmh"].max())

# 10. Final result
print("\n========== VALIDATION RESULT ==========")

if (
    len(df) == 100000
    and len(df.columns) == 33
    and duplicate_rows == 0
    and duplicate_ids == 0
    and invalid_dates == 0
    and negative_speeds == 0
    and invalid_binary == 0
):
    print("SUCCESS: Final dataset passed validation!")
else:
    print("WARNING: Please check the validation results.")

print("\n========== VALIDATION COMPLETED ==========")