# 🚦 RoadSafe Analytics
## Multi-City Road Accident Data Analysis Dashboard

RoadSafe Analytics is a Python-based data analytics project that explores road accident patterns across five Indian cities. The project combines data collection, preprocessing, data validation, SQLite database storage, SQL analysis, 11 data visualizations, and an interactive Flask-based web dashboard.

> **Project Scope:** This is a Data Analytics project. It does not use Machine Learning and does not predict future accidents.

---

## 1. Team Members and Responsibilities

| S.No. | Team Member Name & PRN | Role and Responsibilities |
|:---:|---|---|
| 1 | **J. Nageswara Rao**<br>PRN: 250200037<br>**(Team Leader)** | Coordinated the project workflow and team activities; guided dataset preparation and preprocessing; integrated preprocessing, SQLite database, visualizations, and Flask dashboard; worked on backend/dashboard implementation, testing, documentation, and final presentation. |
| 2 | **K. Mahesh**<br>PRN: 250200391 | Data Preprocessing – Dataset inspection, cleaning, missing-value handling, duplicate removal, outlier handling, and validation. |
| 3 | **B. Teja Naik**<br>PRN: 250200211 | Data Visualization – Data analysis, chart creation, and graphical representation of accident patterns. |
| 4 | **M. Hemanth Kumar**<br>PRN: 250200208 | Database and SQL – SQLite database creation, data storage, and SQL queries. |

---

## 2. Project Objectives

- Collect and analyze road accident data from Kaggle.
- Inspect and clean the dataset.
- Handle missing values, duplicate records, outliers, and inconsistent data.
- Perform data encoding wherever required.
- Store the cleaned dataset in an SQLite database.
- Execute SQL queries to extract meaningful insights.
- Create meaningful visualizations using Matplotlib and Seaborn.
- Develop an interactive web dashboard using Flask.
- Display charts, tables, summary statistics, and key insights.

---

## 3. Dataset Information

| Dataset Detail | Information |
|---|---|
| Dataset Name | Traffic Accident RoadSafe |
| Dataset Source | Kaggle |
| Original Dataset Columns | 50 |
| Selected Columns | 33 |
| Excluded Columns | 17 |
| Raw Records | 100,300 |
| Duplicate Records Removed | 300 |
| Final Records | 100,000 |
| Final Columns | 33 |
| Cities | 5 |
| Years Covered | 2023–2025 |

**Dataset Source:**

https://www.kaggle.com/datasets/dhruv5737/traffic-accident-roadsafe

### Cities Included

- Delhi
- Mumbai
- Bengaluru
- Ahmedabad
- Surat

We selected 33 relevant columns from the original 50-column dataset for our analysis.

---

## 4. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Pandas | Data inspection and preprocessing |
| NumPy | Numerical operations |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| SQLite | Relational database storage |
| SQL | Data querying and analysis |
| Flask | Backend web framework |
| HTML | Dashboard structure |
| CSS | Dashboard styling |
| JavaScript | Interactive dashboard functionality |

---

## 5. Data Preprocessing

Data preprocessing was performed to improve dataset quality and consistency.

### Preprocessing Steps

1. Inspected the raw dataset and its columns.
2. Checked data types and missing values.
3. Removed 300 exact duplicate records.
4. Checked duplicate accident IDs.
5. Standardized city names and categorical values.
6. Converted selected binary columns into 0 and 1.
7. Processed date and temperature fields.
8. Inspected outliers in numerical columns.
9. Corrected invalid negative speed-limit values.
10. Handled missing values according to the meaning of each column.
11. Validated the final cleaned dataset.

### 5.1 Cleaned Dataset Files

The `Data/Cleaned/` directory contains three CSV files:

1. `cleaned_accidents_backup.csv`
2. `cleaned_accidents_final.csv`
3. `cleaned_accidents.csv`

These files represent the cleaned dataset versions maintained during the preprocessing workflow.

The final cleaned dataset used for database creation is:

`cleaned_accidents.csv`

### 5.2 Missing Value Handling

The following missing-value counts remain in the final dataset:

| Column | Missing Values |
|---|---:|
| seatbelt_used | 72,140 |
| helmet_used | 57,995 |

**Reason for preserving these values:**

- Seatbelt information is applicable mainly to car records in this dataset.
- Helmet information is applicable mainly to two-wheeler records in this dataset.
- Non-applicable or unavailable values were preserved as missing instead of replacing them with zero.
- Zero would indicate that safety equipment was not used.
- Missing values should not automatically be interpreted as non-use.

This approach prevents incorrect interpretation of safety equipment usage.

Missing values in `temperature_c` were handled using the median value.

> **Important:** Missing values in the seatbelt and helmet columns were not blindly replaced with zero because doing so could produce misleading safety conclusions.

### 5.3 Final Validation Results

| Validation Check | Result |
|---|---:|
| Final Dataset Rows | 100,000 |
| Final Dataset Columns | 33 |
| Duplicate Rows | 0 |
| Duplicate Accident IDs | 0 |
| Missing Temperature Values | 0 |
| Missing Seatbelt Values | 72,140 |
| Missing Helmet Values | 57,995 |

---

## 6. Data Visualizations

RoadSafe Analytics generates and displays **11 meaningful visualizations** using Matplotlib and Seaborn.

### Original Six Visualizations

1. **City-wise Accident Analysis** – Compares accident records across five cities.
2. **Accident Severity Distribution** – Displays Low, Medium, High, and Critical accident categories.
3. **Year-wise Accident Analysis** – Compares accident records from 2023 to 2025.
4. **Weather-wise Accident Analysis** – Examines accident records under different weather conditions.
5. **Vehicle Type Analysis** – Compares accidents by primary vehicle type.
6. **Hourly Accident Analysis** – Shows accident distribution across different hours.

### Five Additional Visualizations

7. **Road Type Analysis** – Examines accidents across different road types.
8. **Road Surface Condition Analysis** – Compares accident records by road-surface condition.
9. **Driver Age Group Analysis** – Examines accident distribution among driver age groups.
10. **Collision Type Analysis** – Compares different collision categories.
11. **Day-Wise Accident Analysis** – Displays accident distribution across the seven days of the week.

All 11 visualizations are displayed through the Flask web dashboard.

---

## 7. SQLite Database and SQL Analysis

The cleaned dataset is stored in an SQLite database.

| Database Detail | Value |
|---|---|
| Database Type | SQLite |
| Database File | `Database/roadsafe.db` |
| Table Name | `accidents` |
| Total Records | 100,000 |
| Total Columns | 33 |

### SQL Analysis

The project performs six SQL analyses:

1. Total number of accidents.
2. City-wise accident count.
3. Severity-wise accident count.
4. Year-wise accident count.
5. Weather-wise accident count.
6. Top accident-prone cities in the available dataset.

### Key SQL Findings

| Analysis | Result |
|---|---|
| Total Records | 100,000 |
| Highest City Count | Delhi – 29,959 |
| Second Highest City Count | Mumbai – 25,196 |
| Most Frequent Severity | Low – 54,790 |
| Most Frequent Weather | Clear – 53,261 |
| 2023 Records | 33,520 |
| 2024 Records | 33,321 |
| 2025 Records | 33,159 |
| Total Injuries | 81,117 |
| Hospitalized Cases | 34,092 |

These results represent the dataset used in this academic project and should not be interpreted as official city-wide accident statistics.

---

## 8. Flask Web Dashboard

RoadSafe Analytics includes an interactive web interface developed using Flask, HTML, CSS, and JavaScript.

### Dashboard Features

- Summary cards showing total accidents, cities, columns, and years.
- Accident insights and key statistics.
- City-wise accident analysis.
- Severity distribution.
- Weather analysis.
- Road and vehicle analysis.
- Hourly accident analysis.
- Five additional extended analysis charts.
- Searchable accident records.
- City and severity filters.
- Page-size selection.
- Pagination.
- Reset controls.

### Extended Analysis

The dashboard includes five additional analytical sections:

- Road Type Analysis
- Road Surface Condition Analysis
- Driver Age Group Analysis
- Collision Type Analysis
- Day-Wise Analysis

---

## 9. Dashboard Screenshots

The following screenshots demonstrate the project interface and its analytical features.

### 9.1 Dashboard and Accident Insights

![RoadSafe Dashboard and Accident Insights](screenshots/dashboard-and-insights.webp)

### 9.2 Accident Analysis Charts

![Accident Analysis Charts](screenshots/accident-analysis-charts.webp)

### 9.3 City Analysis

![City Analysis](screenshots/city-analysis.webp)

### 9.4 Road and Vehicle Analysis

![Road and Vehicle Analysis](screenshots/road-and-vehicle-analysis.webp)

### 9.5 Extended Accident Analysis – Five Additional Charts

![Extended Accident Analysis](screenshots/More_Analysis_Visualizations.webp)

---

## 10. Project Folder Structure

```text
RoadSafe_Analytics/
│
├── Data/
│   ├── Raw/
│   │   └── RoadSafe_Traffic_Accidents_.csv
│   │
│   └── Cleaned/
│       ├── cleaned_accidents_backup.csv
│       ├── cleaned_accidents_final.csv
│       └── cleaned_accidents.csv
│
├── Database/
│   ├── create_database.py
│   ├── sql_queries.py
│   └── roadsafe.db
│
├── Preprocessing/
│   ├── check_outliers.py
│   ├── check_values.py
│   ├── clean_data.py
│   ├── handle_missing_values.py
│   ├── handle_outliers.py
│   ├── inspect_data.py
│   ├── inspect_outlier_values.py
│   └── validate_data.py
│
├── Visualization/
│   └── create_charts.py
│
├── static/
│   └── charts/
│       ├── city_accidents.png
│       ├── severity_distribution.png
│       ├── year_accidents.png
│       ├── weather_accidents.png
│       ├── vehicle_accidents.png
│       ├── hourly_accidents.png
│       ├── road_type_accidents.png
│       ├── road_surface_accidents.png
│       ├── driver_age_accidents.png
│       ├── collision_type_accidents.png
│       └── daywise_accidents.png
│
├── templates/
│   └── index.html
│
├── screenshots/
│   ├── dashboard-and-insights.webp
│   ├── accident-analysis-charts.webp
│   ├── city-analysis.webp
│   ├── road-and-vehicle-analysis.webp
│   └── more-analysis.webp
│
├── app.py
├── requirements.txt
├── .gitignore
└── README.md
```

---

## 11. How to Run the Project

Run the following commands from the main `RoadSafe_Analytics` folder.

### Step 1: Install Required Libraries

```bash
pip install -r requirements.txt
```

### Step 2: Start the Flask Application

```bash
python app.py
```

### Step 3: Open the Dashboard

Open the following address in your browser:

```text
http://127.0.0.1:5000
```

### Optional: Run SQL Analysis

```bash
python Database/sql_queries.py
```

### Optional: Validate the Dataset

```bash
python Preprocessing/validate_data.py
```

### Optional: Generate All Visualizations

```bash
python Visualization/create_charts.py
```

---

## 12. Conclusion

RoadSafe Analytics demonstrates a complete data analytics workflow for exploring road accident records across five cities.

The project combines data collection, preprocessing, missing-value handling, duplicate removal, outlier inspection, data validation, SQLite database storage, SQL analysis, 11 visualizations, and an interactive Flask web dashboard.

The dashboard allows users to explore accident patterns through summary statistics, analytical charts, insights, and searchable accident records.

This project demonstrates how data analytics and visualization can help users understand road accident patterns and road-safety-related information.

---

**RoadSafe Analytics – Drive Safe. Save Lives.**# 🚦 RoadSafe Analytics
## Multi-City Road Accident Data Analysis Dashboard

RoadSafe Analytics is a Python-based data analytics project that explores road accident patterns across five Indian cities. The project combines data collection, preprocessing, data validation, SQLite database storage, SQL analysis, 11 data visualizations, and an interactive Flask-based web dashboard.

> **Project Scope:** This is a Data Analytics project. It does not use Machine Learning and does not predict future accidents.

---

## 1. Team Members and Responsibilities

| S.No. | Team Member Name & PRN | Role and Responsibilities |
|:---:|---|---|
| 1 | **J. Nageswara Rao**<br>PRN: 250200037<br>**(Team Leader)** | Coordinated the project workflow and team activities; guided dataset preparation and preprocessing; integrated preprocessing, SQLite database, visualizations, and Flask dashboard; worked on backend/dashboard implementation, testing, documentation, and final presentation. |
| 2 | **K. Mahesh**<br>PRN: 250200391 | Data Preprocessing – Dataset inspection, cleaning, missing-value handling, duplicate removal, outlier handling, and validation. |
| 3 | **B. Teja Naik**<br>PRN: 250200211 | Data Visualization – Data analysis, chart creation, and graphical representation of accident patterns. |
| 4 | **M. Hemanth Kumar**<br>PRN: 250200208 | Database and SQL – SQLite database creation, data storage, and SQL queries. |

---

## 2. Project Objectives

- Collect and analyze road accident data from Kaggle.
- Inspect and clean the dataset.
- Handle missing values, duplicate records, outliers, and inconsistent data.
- Perform data encoding wherever required.
- Store the cleaned dataset in an SQLite database.
- Execute SQL queries to extract meaningful insights.
- Create meaningful visualizations using Matplotlib and Seaborn.
- Develop an interactive web dashboard using Flask.
- Display charts, tables, summary statistics, and key insights.

---

## 3. Dataset Information

| Dataset Detail | Information |
|---|---|
| Dataset Name | Traffic Accident RoadSafe |
| Dataset Source | Kaggle |
| Original Dataset Columns | 50 |
| Selected Columns | 33 |
| Excluded Columns | 17 |
| Raw Records | 100,300 |
| Duplicate Records Removed | 300 |
| Final Records | 100,000 |
| Final Columns | 33 |
| Cities | 5 |
| Years Covered | 2023–2025 |

**Dataset Source:**

https://www.kaggle.com/datasets/dhruv5737/traffic-accident-roadsafe

### Cities Included

- Delhi
- Mumbai
- Bengaluru
- Ahmedabad
- Surat

We selected 33 relevant columns from the original 50-column dataset for our analysis.

---

## 4. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Pandas | Data inspection and preprocessing |
| NumPy | Numerical operations |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| SQLite | Relational database storage |
| SQL | Data querying and analysis |
| Flask | Backend web framework |
| HTML | Dashboard structure |
| CSS | Dashboard styling |
| JavaScript | Interactive dashboard functionality |

---

## 5. Data Preprocessing

Data preprocessing was performed to improve dataset quality and consistency.

### Preprocessing Steps

1. Inspected the raw dataset and its columns.
2. Checked data types and missing values.
3. Removed 300 exact duplicate records.
4. Checked duplicate accident IDs.
5. Standardized city names and categorical values.
6. Converted selected binary columns into 0 and 1.
7. Processed date and temperature fields.
8. Inspected outliers in numerical columns.
9. Corrected invalid negative speed-limit values.
10. Handled missing values according to the meaning of each column.
11. Validated the final cleaned dataset.

### 5.1 Cleaned Dataset Files

The `Data/Cleaned/` directory contains three CSV files:

1. `cleaned_accidents_backup.csv`
2. `cleaned_accidents_final.csv`
3. `cleaned_accidents.csv`

These files represent the cleaned dataset versions maintained during the preprocessing workflow.

The final cleaned dataset used for database creation is:

`cleaned_accidents.csv`

### 5.2 Missing Value Handling

The following missing-value counts remain in the final dataset:

| Column | Missing Values |
|---|---:|
| seatbelt_used | 72,140 |
| helmet_used | 57,995 |

**Reason for preserving these values:**

- Seatbelt information is applicable mainly to car records in this dataset.
- Helmet information is applicable mainly to two-wheeler records in this dataset.
- Non-applicable or unavailable values were preserved as missing instead of replacing them with zero.
- Zero would indicate that safety equipment was not used.
- Missing values should not automatically be interpreted as non-use.

This approach prevents incorrect interpretation of safety equipment usage.

Missing values in `temperature_c` were handled using the median value.

> **Important:** Missing values in the seatbelt and helmet columns were not blindly replaced with zero because doing so could produce misleading safety conclusions.

### 5.3 Final Validation Results

| Validation Check | Result |
|---|---:|
| Final Dataset Rows | 100,000 |
| Final Dataset Columns | 33 |
| Duplicate Rows | 0 |
| Duplicate Accident IDs | 0 |
| Missing Temperature Values | 0 |
| Missing Seatbelt Values | 72,140 |
| Missing Helmet Values | 57,995 |

---

## 6. Data Visualizations

RoadSafe Analytics generates and displays **11 meaningful visualizations** using Matplotlib and Seaborn.

### Original Six Visualizations

1. **City-wise Accident Analysis** – Compares accident records across five cities.
2. **Accident Severity Distribution** – Displays Low, Medium, High, and Critical accident categories.
3. **Year-wise Accident Analysis** – Compares accident records from 2023 to 2025.
4. **Weather-wise Accident Analysis** – Examines accident records under different weather conditions.
5. **Vehicle Type Analysis** – Compares accidents by primary vehicle type.
6. **Hourly Accident Analysis** – Shows accident distribution across different hours.

### Five Additional Visualizations

7. **Road Type Analysis** – Examines accidents across different road types.
8. **Road Surface Condition Analysis** – Compares accident records by road-surface condition.
9. **Driver Age Group Analysis** – Examines accident distribution among driver age groups.
10. **Collision Type Analysis** – Compares different collision categories.
11. **Day-Wise Accident Analysis** – Displays accident distribution across the seven days of the week.

All 11 visualizations are displayed through the Flask web dashboard.

---

## 7. SQLite Database and SQL Analysis

The cleaned dataset is stored in an SQLite database.

| Database Detail | Value |
|---|---|
| Database Type | SQLite |
| Database File | `Database/roadsafe.db` |
| Table Name | `accidents` |
| Total Records | 100,000 |
| Total Columns | 33 |

### SQL Analysis

The project performs six SQL analyses:

1. Total number of accidents.
2. City-wise accident count.
3. Severity-wise accident count.
4. Year-wise accident count.
5. Weather-wise accident count.
6. Top accident-prone cities in the available dataset.

### Key SQL Findings

| Analysis | Result |
|---|---|
| Total Records | 100,000 |
| Highest City Count | Delhi – 29,959 |
| Second Highest City Count | Mumbai – 25,196 |
| Most Frequent Severity | Low – 54,790 |
| Most Frequent Weather | Clear – 53,261 |
| 2023 Records | 33,520 |
| 2024 Records | 33,321 |
| 2025 Records | 33,159 |
| Total Injuries | 81,117 |
| Hospitalized Cases | 34,092 |

These results represent the dataset used in this academic project and should not be interpreted as official city-wide accident statistics.

---

## 8. Flask Web Dashboard

RoadSafe Analytics includes an interactive web interface developed using Flask, HTML, CSS, and JavaScript.

### Dashboard Features

- Summary cards showing total accidents, cities, columns, and years.
- Accident insights and key statistics.
- City-wise accident analysis.
- Severity distribution.
- Weather analysis.
- Road and vehicle analysis.
- Hourly accident analysis.
- Five additional extended analysis charts.
- Searchable accident records.
- City and severity filters.
- Page-size selection.
- Pagination.
- Reset controls.

### Extended Analysis

The dashboard includes five additional analytical sections:

- Road Type Analysis
- Road Surface Condition Analysis
- Driver Age Group Analysis
- Collision Type Analysis
- Day-Wise Analysis

---

## 9. Dashboard Screenshots

The following screenshots demonstrate the project interface and its analytical features.

### 9.1 Dashboard and Accident Insights

![RoadSafe Dashboard and Accident Insights](screenshots/dashboard-and-insights.webp)

### 9.2 Accident Analysis Charts

![Accident Analysis Charts](screenshots/accident-analysis-charts.webp)

### 9.3 City Analysis

![City Analysis](screenshots/city-analysis.webp)

### 9.4 Road and Vehicle Analysis

![Road and Vehicle Analysis](screenshots/road-and-vehicle-analysis.webp)

### 9.5 Extended Accident Analysis – Five Additional Charts

![Extended Accident Analysis](screenshots/more-analysis.webp)

---

## 10. Project Folder Structure

```text
RoadSafe_Analytics/
│
├── Data/
│   ├── Raw/
│   │   └── RoadSafe_Traffic_Accidents_.csv
│   │
│   └── Cleaned/
│       ├── cleaned_accidents_backup.csv
│       ├── cleaned_accidents_final.csv
│       └── cleaned_accidents.csv
│
├── Database/
│   ├── create_database.py
│   ├── sql_queries.py
│   └── roadsafe.db
│
├── Preprocessing/
│   ├── check_outliers.py
│   ├── check_values.py
│   ├── clean_data.py
│   ├── handle_missing_values.py
│   ├── handle_outliers.py
│   ├── inspect_data.py
│   ├── inspect_outlier_values.py
│   └── validate_data.py
│
├── Visualization/
│   └── create_charts.py
│
├── static/
│   └── charts/
│       ├── city_accidents.png
│       ├── severity_distribution.png
│       ├── year_accidents.png
│       ├── weather_accidents.png
│       ├── vehicle_accidents.png
│       ├── hourly_accidents.png
│       ├── road_type_accidents.png
│       ├── road_surface_accidents.png
│       ├── driver_age_accidents.png
│       ├── collision_type_accidents.png
│       └── daywise_accidents.png
│
├── templates/
│   └── index.html
│
├── screenshots/
│   ├── dashboard-and-insights.webp
│   ├── accident-analysis-charts.webp
│   ├── city-analysis.webp
│   ├── road-and-vehicle-analysis.webp
│   └── more-analysis.webp
│
├── app.py
├── requirements.txt
├── .gitignore
└── README.md
```

---

## 11. How to Run the Project

Run the following commands from the main `RoadSafe_Analytics` folder.

### Step 1: Install Required Libraries

```bash
pip install -r requirements.txt
```

### Step 2: Start the Flask Application

```bash
python app.py
```

### Step 3: Open the Dashboard

Open the following address in your browser:

```text
http://127.0.0.1:5000
```

### Optional: Run SQL Analysis

```bash
python Database/sql_queries.py
```

### Optional: Validate the Dataset

```bash
python Preprocessing/validate_data.py
```

### Optional: Generate All Visualizations

```bash
python Visualization/create_charts.py
```

---

## 12. Conclusion

RoadSafe Analytics demonstrates a complete data analytics workflow for exploring road accident records across five cities.

The project combines data collection, preprocessing, missing-value handling, duplicate removal, outlier inspection, data validation, SQLite database storage, SQL analysis, 11 visualizations, and an interactive Flask web dashboard.

The dashboard allows users to explore accident patterns through summary statistics, analytical charts, insights, and searchable accident records.

This project demonstrates how data analytics and visualization can help users understand road accident patterns and road-safety-related information.

---

**RoadSafe Analytics – Drive Safe. Save Lives.**