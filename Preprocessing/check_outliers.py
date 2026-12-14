import pandas as pd

# Load cleaned dataset
df = pd.read_csv("Data/Cleaned/cleaned_accidents.csv")

# Numerical columns for outlier checking
columns = [
    "speed_limit_kmh",
    "temperature_c",
    "num_vehicles_involved",
    "num_injuries"
]

print("\n========== OUTLIER DETECTION ==========\n")

for col in columns:

    data = df[col].dropna()

    Q1 = data.quantile(0.25)
    Q3 = data.quantile(0.75)

    IQR = Q3 - Q1

    lower_limit = Q1 - 1.5 * IQR
    upper_limit = Q3 + 1.5 * IQR

    outliers = data[(data < lower_limit) | (data > upper_limit)]

    print("COLUMN:", col)
    print("Q1:", Q1)
    print("Q3:", Q3)
    print("IQR:", IQR)
    print("Lower Limit:", lower_limit)
    print("Upper Limit:", upper_limit)
    print("Outliers Count:", len(outliers))
    print("-----------------------------------")

print("\nOutlier detection completed!")