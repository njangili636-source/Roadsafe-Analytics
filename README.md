# 🚦 RoadSafe Analytics
## Multi-City Road Accident Data Analysis Dashboard

RoadSafe Analytics is a Python-based data analytics project that explores road accident patterns across five Indian cities. The project combines data inspection and preprocessing, validation, SQLite database storage, SQL analysis, data visualizations, and a Flask-based web dashboard.

> **Project scope:** This is a data analytics project. It does not use Machine Learning and does not predict future accidents.

---
### Dataset Information

- **Dataset Name:** Traffic Accident RoadSafe
- **Dataset Source:** Kaggle
- **Dataset Link:** https://www.kaggle.com/datasets/dhruv5737/traffic-accident-roadsafe
- **Original Dataset Columns:** 50
- **Selected Columns:** 33
- **Excluded Columns:** 17
- **Final Records:** 100,000
- **Final Columns:** 33

We selected 33 relevant columns from the original 50-column dataset for our RoadSafe Analytics project.

## 1. Team Members and Responsibilities

| S.No. | Team Member Name & PRN | Role and Responsibilities |
|:---:|---|---|
| 1 | **J. Nageswara Rao**<br>PRN: 250200037<br>**(Team Leader)** | Coordinated the project workflow and team activities; guided dataset preparation and preprocessing; integrated preprocessing, the SQLite database, visualizations, and Flask dashboard; worked on backend/dashboard implementation and testing; coordinated project documentation and final presentation. |
| 2 | **K. Mahesh**<br>PRN: 250200391 | Data preprocessing: dataset inspection, cleaning, handling missing values and duplicates, standardization, and validation. |
| 3 | **B. Teja Naik**<br>PRN: 250200211 | Data visualization: preparing and checking charts to communicate accident patterns and comparisons. |
| 4 | **M. Hemanth Kumar**<br>PRN: 250200208 | Database and SQL: SQLite database preparation, table storage, and SQL analysis queries. |

**Team note:** All team members should understand the overall project workflow, dataset, dashboard features, and project findings for the demonstration and viva.

---

## 2. Project Objectives

- Inspect, clean, and validate road accident records.
- Analyze accident patterns by city, year, hour, weather, severity, and vehicle type.
- Store the cleaned dataset in an SQLite database.
- Perform SQL queries to extract useful summaries.
- Create visualizations that make accident patterns easier to understand.
- Build a web dashboard to display summary cards, insights, charts, and searchable accident records.

## 3. Dataset Overview

| Dataset Detail | Value |
|---|---:|
| Raw records | 100,300 |
| Exact duplicate rows removed | 300 |
| Cleaned records | 100,000 |
| Columns | 33 |
| Cities | 5 |
| Years covered | 2023–2025 |

**Cities included:** Delhi, Mumbai, Bengaluru, Ahmedabad, and Surat.

The dataset includes fields such as accident ID, date, time, city, district, road name and type, weather condition, road surface condition, severity, vehicles involved, injuries, driver information, and road-safety indicators.

> **Dataset note:** Describe this as the dataset used for this academic project. Do not claim it is an official government dataset unless its source and provenance have been independently verified.

## 4. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Pandas and NumPy | Data inspection, cleaning, and data operations |
| Matplotlib and Seaborn | Data visualization |
| SQLite | Local relational database storage |
| SQL | Querying and summarizing accident records |
| Flask | Python web application backend |
| HTML, CSS, JavaScript | Dashboard layout and interactive features |

## 5. Data Preprocessing

The preprocessing workflow includes:

1. Inspecting the raw dataset, its shape, columns, and data types.
2. Removing exact duplicate records.
3. Checking for duplicate accident IDs.
4. Standardizing city names and categorical values such as severity and driver gender.
5. Converting selected binary fields into `0` and `1` values.
6. Processing date and temperature fields into suitable formats.
7. Handling missing values where appropriate.
8. Saving the cleaned dataset for database storage and analysis.

### Validation Results

The cleaned dataset passed the project's basic validation checks:

| Validation Check | Result |
|---|---:|
| Dataset shape | 100,000 rows × 33 columns |
| Duplicate rows | 0 |
| Duplicate accident IDs | 0 |
| Missing dates | 0 |
| Severity categories | Low, Medium, High, Critical |
| Driver gender categories | Male, Female, Unknown |
| Checked binary fields | Only 0 and 1 |

Missing values in `temperature_c` were handled using the median value (29.2°C). The final dataset contains no missing temperature values. Missing values remain in `seatbelt_used` (72,140) and `helmet_used` (57,995). These values are preserved because seatbelt information is applicable mainly to cars, while helmet information is applicable mainly to two-wheelers. They are not incorrectly treated as zero or "No".

## 6. Data Visualizations

The project generates and displays six visualizations:

1. **City-wise accident count** – compares accident records across the five cities.
2. **Accident severity distribution** – shows the distribution of Low, Medium, High, and Critical records.
3. **Year-wise accident count** – compares records across 2023, 2024, and 2025.
4. **Weather-wise accident count** – compares accident records under different weather conditions.
5. **Accidents by vehicle type** – compares the primary vehicle categories.
6. **Hourly accident analysis** – displays how records are distributed across hours of the day.

## 7. SQLite Database and SQL Analysis

The cleaned records are stored in an SQLite database.

- **Database file:** `Database/roadsafe.db`
- **Table:** `accidents`
- **Records stored:** 100,000
- **Columns stored:** 33

The SQL analysis script performs six analyses:

1. Total number of accidents.
2. City-wise accident count.
3. Severity-wise accident count.
4. Year-wise accident count.
5. Weather-wise accident count.
6. Top accident-prone cities in the available dataset.

### Key SQL Findings

| Analysis | Result |
|---|---|
| Total records | 100,000 |
| Highest count among cities | Delhi – 29,959 |
| Second-highest city count | Mumbai – 25,196 |
| Most frequent severity category | Low – 54,790 |
| Most frequent weather category | Clear – 53,261 |
| Year-wise counts | 2023: 33,520; 2024: 33,321; 2025: 33,159 |

These are counts from the dataset used in this project; they should not be interpreted as official city-wide accident statistics.

## 8. Flask Dashboard Features

The RoadSafe Analytics dashboard provides:

- Summary cards for total accidents, total cities, dataset columns, and years covered.
- Accident Insights cards for the highest-count city, most common weather, most common severity, total injuries, and hospitalized records.
- Year-wise and hourly accident analysis.
- Severity distribution analysis.
- Weather-wise accident analysis.
- Road and vehicle analysis.
- City-wise accident comparison.
- Accident Data Records table.
- Search by accident ID, city, or road details.
- City and severity filters.
- Page-size selection, pagination, and reset controls.

## 9. Dashboard Screenshots

The following screenshots show the dashboard interface and its main analysis sections.

### 9.1 Dashboard and Accident Insights

![RoadSafe Dashboard and Accident Insights](screenshots/dashboard-and-insights.webp)

### 9.2 Accident, Severity, Weather, and Vehicle Analysis

![Accident Analysis Charts](screenshots/accident-analysis-charts.webp)

### 9.3 City-wise Accident Analysis and Data Records

![City Analysis and Accident Records](screenshots/city-analysis.webp)

### 9.4 Road and Vehicle Analysis

![Road and Vehicle Analysis](screenshots/road-and-vehicle-analysis.webp)

## 10. Project Folder Structure

The structure below reflects the main project folders and files. Chart image filenames should match the filenames referenced by the dashboard. The screenshots in this README package are stored in the `screenshots/` folder.

```text
RoadSafe_Analytics/
│
├── Data/
│   ├── Raw/
│   │   └── RoadSafe_Traffic_Accidents_.csv
│   └── Cleaned/
│       └── cleaned_accidents.csv
│
├── Database/
│   ├── create_database.py
│   ├── sql_queries.py
│   └── roadsafe.db
│
|
|_____ScreenShots
|
|
|
├── Preprocessing/
│   ├── inspect_data.py
│   ├── check_values.py
│   ├── clean_data.py
│   └── validate_data.py
│
├── Static/
│   └── charts/
│       ├── city_accidents.png
│       ├── severity_distribution.png
│       ├── year_accidents.png
│       ├── weather_accidents.png
│       ├── vehicle_accidents.png
│       └── hourly_accidents.png
│
├── Templates/
│   └── index.html
│
├── Visualization/
│   └── create_charts.py
│
├── app.py
├── requirements.txt
└── README.md
```

**Note about empty folders:** Separate `css`, `js`, or general `images` folders are not required if they contain no files and the dashboard does not reference them. You can remove empty folders. Keep `Static/charts` (or the exact static chart path configured in `app.py`) because the dashboard uses the generated chart images. If you later move CSS or JavaScript into separate files, then create and document those folders.

## 11. How to Run the Project

Run the commands from the main `RoadSafe_Analytics` project folder in a terminal.

### Step 1: Install the required libraries

```bash
pip install flask pandas numpy matplotlib seaborn
```

### Step 2: Start the Flask dashboard

```bash
python app.py
```

### Step 3: Open the dashboard

Open this address in a browser:

```text
http://127.0.0.1:5000
```

### Optional: Run SQL analysis

```bash
python Database/sql_queries.py
```

### Optional: Validate the cleaned dataset

```bash
python Preprocessing/validate_data.py
```

## 12. Conclusion

RoadSafe Analytics demonstrates a complete data analytics workflow for exploring road accident records across multiple cities. It combines data preprocessing, validation, SQLite database storage, SQL queries, visualizations, and a Flask web dashboard. The dashboard helps users explore accident patterns through summary statistics, analytical charts, insights, and searchable records.

**Drive Safe. Save Lives.**
