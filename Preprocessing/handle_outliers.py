import pandas as pd
from pathlib import Path

# File paths
input_file = "Data/Cleaned/cleaned_accidents.csv"
output_file = "Data/Cleaned/cleaned_accidents_final.csv"
backup_file = "Data/Cleaned/cleaned_accidents_backup.csv"

# Load dataset
df = pd.read_csv(input_file)

print("========== OUTLIER HANDLING ==========")

# Create backup
df.to_csv(backup_file, index=False)

# Check negative speed limits
negative_count = (df["speed_limit_kmh"] < 0).sum()

print("Negative Speed Limit Values:", negative_count)

# Replace invalid negative values with missing values
df.loc[df["speed_limit_kmh"] < 0, "speed_limit_kmh"] = pd.NA

# Fill missing speed limits using median
median_speed = df["speed_limit_kmh"].median()

df["speed_limit_kmh"] = df["speed_limit_kmh"].fillna(median_speed)

# Save final dataset
df.to_csv(output_file, index=False)

print("Invalid values handled:", negative_count)
print("Median Speed Limit:", median_speed)
print("Final Records:", len(df))
print("Final Columns:", len(df.columns))

print("\nOutlier Handling Completed Successfully!")