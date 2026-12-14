import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

DATASET_PATH = BASE_DIR / "Data" / "Cleaned" / "cleaned_accidents_final.csv"

df = pd.read_csv(DATASET_PATH)

print("========== MISSING VALUES BEFORE HANDLING ==========")

print(df.isnull().sum())

# Fill temperature using median
temperature_median = df["temperature_c"].median()

df["temperature_c"] = df["temperature_c"].fillna(temperature_median)

print("\nTemperature Median:", temperature_median)

print("\n========== MISSING VALUES AFTER HANDLING ==========")

print(df.isnull().sum())

# Save final dataset
df.to_csv(DATASET_PATH, index=False)

print("\nMissing Value Handling Completed Successfully!")
print("\nREASON FOR PRESERVING MISSING VALUES:")
print("1. Seatbelt data is applicable mainly to cars.")
print("2. Helmet data is applicable mainly to two-wheelers.")
print("3. Missing values in these columns are not treated as 0.")
print("4. Original missing values are preserved to avoid incorrect data.")

print("Final Records:", len(df))
print("Final Columns:", len(df.columns))