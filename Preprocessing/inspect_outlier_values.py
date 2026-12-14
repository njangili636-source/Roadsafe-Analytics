import pandas as pd

df = pd.read_csv("Data/Cleaned/cleaned_accidents.csv")

columns = [
    "speed_limit_kmh",
    "temperature_c",
    "num_vehicles_involved",
    "num_injuries"
]

print("\n========== OUTLIER VALUE INSPECTION ==========\n")

for col in columns:

    data = df[col].dropna()

    Q1 = data.quantile(0.25)
    Q3 = data.quantile(0.75)
    IQR = Q3 - Q1

    lower = Q1 - 1.5 * IQR
    upper = Q3 + 1.5 * IQR

    outliers = data[(data < lower) | (data > upper)]

    print("\nCOLUMN:", col)
    print("Minimum:", data.min())
    print("Maximum:", data.max())
    print("Outlier Values:")
    print(outliers.value_counts().sort_index().to_string())

    print("-----------------------------------")

print("\nInspection completed!")