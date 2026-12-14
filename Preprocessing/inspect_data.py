import pandas as pd
from pathlib import Path

# Project folder
BASE_DIR = Path(__file__).resolve().parent.parent

# Dataset path
DATASET_PATH = BASE_DIR / "Data" / "Raw" / "RoadSafe_Traffic_Accidents_.csv"

# Load dataset
df = pd.read_csv(DATASET_PATH)

# 1. Dataset information
print("\n========== DATASET INFORMATION ==========")

print("Total Rows:", df.shape[0])
print("Total Columns:", df.shape[1])

# 2. First five records
print("\n========== FIRST 5 RECORDS ==========")

print(df.head())

# 3. Column names
print("\n========== COLUMN NAMES ==========")

print(df.columns.tolist())

# 4. Data types
print("\n========== DATA TYPES ==========")

print(df.dtypes)

# 5. Missing values
print("\n========== MISSING VALUES ==========")

print(df.isnull().sum())

# 6. Total missing values
print("\nTotal Missing Values:", df.isnull().sum().sum())

# 7. Duplicate records
print("\n========== DUPLICATE RECORDS ==========")

print("Total Duplicates:", df.duplicated().sum())

# 8. Statistical summary
print("\n========== STATISTICAL SUMMARY ==========")

print(df.describe(include="all").T)

print("\n========== INSPECTION COMPLETED ==========")