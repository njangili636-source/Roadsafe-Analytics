import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

DATASET_PATH = BASE_DIR / "Data" / "Cleaned" / "cleaned_accidents_final.csv"

df = pd.read_csv(DATASET_PATH)

columns = [
    "weather_condition",
    "road_surface_condition",
    "severity",
    "driver_age_group",
    "driver_gender",
    "collision_type",
    "vehicle_type_primary",
    "day_of_week",
    "road_type",
    "temperature_c"
]

for column in columns:

    print("\n================================")
    print("COLUMN:", column)
    print("================================")

    print(df[column].value_counts(dropna=False).to_string())

print("\nCATEGORICAL VALUE CHECK COMPLETED")

# DATE COLUMN CHECK

print("\n========== DATE COLUMN CHECK ==========")

print("\nOriginal date values:")
print(df["date"].head(20).to_string(index=False))

print("\nOriginal missing dates:")
print(df["date"].isna().sum())

converted = pd.to_datetime(df["date"], errors="coerce")

invalid = converted.isna() & df["date"].notna()

print("\nDates that failed conversion:")
print(df.loc[invalid, "date"].head(30).to_string(index=False))

print("\nTotal invalid dates:", invalid.sum())

print("\nDATE CHECK COMPLETED")

print("\n========== VEHICLE TYPE ANALYSIS ==========")

print(df["vehicle_type_primary"].value_counts(dropna=False))

print("\n========== SEATBELT ANALYSIS ==========")

print(df.groupby("vehicle_type_primary")["seatbelt_used"].apply(
    lambda x: x.isnull().sum()
))

print("\n========== HELMET ANALYSIS ==========")

print(df.groupby("vehicle_type_primary")["helmet_used"].apply(
    lambda x: x.isnull().sum()
))