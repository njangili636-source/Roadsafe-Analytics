import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# ==========================================
# ROADSAFE ANALYTICS - DATA VISUALIZATION
# ==========================================

BASE_DIR = Path(__file__).resolve().parent.parent

DB_PATH = BASE_DIR / "Database" / "roadsafe.db"

CHART_PATH = BASE_DIR / "static" / "charts"
CHART_PATH.mkdir(parents=True, exist_ok=True)

# Connect to database
conn = sqlite3.connect(DB_PATH)

df = pd.read_sql_query("SELECT * FROM accidents", conn)

conn.close()

# ==========================================
# DARK DASHBOARD CHART THEME
# ==========================================

BG_COLOR = "#07182F"
AXIS_COLOR = "#0B2340"
TEXT_COLOR = "#EAF4FF"
GRID_COLOR = "#24415F"

sns.set_theme(style="darkgrid")

plt.rcParams.update({
    "figure.facecolor": BG_COLOR,
    "axes.facecolor": AXIS_COLOR,
    "axes.edgecolor": GRID_COLOR,
    "axes.labelcolor": TEXT_COLOR,
    "text.color": TEXT_COLOR,
    "xtick.color": TEXT_COLOR,
    "ytick.color": TEXT_COLOR,
    "grid.color": GRID_COLOR,
    "grid.alpha": 0.45,
    "font.family": "DejaVu Sans",
    "font.size": 10,
    "axes.titleweight": "bold",
    "axes.titlecolor": TEXT_COLOR,
    "savefig.facecolor": BG_COLOR
})


# Common chart formatting function

def finish_chart(filename):

    plt.tight_layout(pad=2)

    plt.savefig(
        CHART_PATH / filename,
        dpi=180,
        facecolor=BG_COLOR,
        bbox_inches="tight"
    )

    plt.close()


# Common bar chart function

def create_bar_chart(data, title, xlabel, ylabel, filename, palette):

    fig, ax = plt.subplots(figsize=(8, 4.5))

    bars = ax.bar(
        data.index.astype(str),
        data.values,
        color=palette,
        edgecolor="#8BCFFF",
        linewidth=0.5,
        width=0.65
    )

    ax.set_title(title, fontsize=14, pad=18)
    ax.set_xlabel(xlabel, labelpad=10)
    ax.set_ylabel(ylabel, labelpad=10)

    ax.grid(axis="y", alpha=0.35)
    ax.grid(axis="x", visible=False)

    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    # Display values above bars
    for bar in bars:

        value = bar.get_height()

        label = (
            f"{value / 1000:.1f}K"
            if value >= 1000
            else f"{value:.0f}"
        )

        ax.text(
            bar.get_x() + bar.get_width() / 2,
            value,
            label,
            ha="center",
            va="bottom",
            color="white",
            fontsize=9,
            fontweight="bold"
        )

    finish_chart(filename)


print("===================================")
print("   ROADSAFE DATA VISUALIZATION")
print("===================================")


# ==========================================
# 1. CITY-WISE ACCIDENT ANALYSIS
# ==========================================

city_data = df["city"].value_counts()

create_bar_chart(
    city_data,
    "City-Wise Accident Comparison",
    "City",
    "Number of Accidents",
    "city_accidents.png",
    ["#2585FF", "#FF982E", "#19C978", "#A83DF0", "#F6BB36"]
)

print("1. City-wise chart created")


# ==========================================
# 2. SEVERITY DISTRIBUTION
# ==========================================

severity_data = df["severity"].value_counts()

severity_order = ["Low", "Medium", "High", "Critical"]

severity_data = severity_data.reindex(
    [s for s in severity_order if s in severity_data.index]
)

severity_colors = [
    "#2585FF",
    "#FF982E",
    "#19C978",
    "#FF405B"
]

fig, ax = plt.subplots(figsize=(7, 5))

wedges, texts, autotexts = ax.pie(
    severity_data.values,
    labels=None,
    autopct="%1.1f%%",
    startangle=90,
    colors=severity_colors[:len(severity_data)],
    pctdistance=0.72,
    wedgeprops={
        "edgecolor": BG_COLOR,
        "linewidth": 2
    },
    textprops={
        "color": "white",
        "fontsize": 10
    }
)

for text in autotexts:
    text.set_fontweight("bold")

ax.legend(
    wedges,
    severity_data.index,
    title="Severity",
    loc="center left",
    bbox_to_anchor=(0.85, 0.5),
    frameon=False,
    labelcolor="white"
)

ax.set_title(
    "Accident Severity Distribution",
    fontsize=14,
    pad=15
)

finish_chart("severity_distribution.png")

print("2. Severity chart created")


# ==========================================
# 3. YEAR-WISE ACCIDENT ANALYSIS
# ==========================================

year_data = df.groupby("year").size().sort_index()

fig, ax = plt.subplots(figsize=(8, 4.5))

ax.plot(
    year_data.index,
    year_data.values,
    color="#2585FF",
    linewidth=3,
    marker="o",
    markersize=9,
    markerfacecolor="#50D8FF",
    markeredgecolor="white",
    markeredgewidth=1.5
)

ax.fill_between(
    year_data.index,
    year_data.values,
    color="#2585FF",
    alpha=0.13
)

ax.set_title(
    "Year-Wise Accident Analysis",
    fontsize=14,
    pad=18
)

ax.set_xlabel("Year")
ax.set_ylabel("Number of Accidents")

ax.set_xticks(year_data.index)

ax.grid(alpha=0.3)

for x, y in zip(year_data.index, year_data.values):

    ax.annotate(
        f"{y / 1000:.1f}K",
        (x, y),
        textcoords="offset points",
        xytext=(0, 12),
        ha="center",
        color="#50D8FF",
        fontweight="bold"
    )

ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)

finish_chart("year_accidents.png")

print("3. Year-wise chart created")


# ==========================================
# 4. WEATHER-WISE ACCIDENT ANALYSIS
# ==========================================

weather_data = df["weather_condition"].value_counts()

create_bar_chart(
    weather_data,
    "Weather-Wise Accident Analysis",
    "Weather Condition",
    "Number of Accidents",
    "weather_accidents.png",
    ["#2585FF", "#FF982E", "#19C978", "#A83DF0", "#FF405B", "#24C7D9"]
)

print("4. Weather chart created")


# ==========================================
# 5. VEHICLE TYPE ANALYSIS
# ==========================================

vehicle_data = df["vehicle_type_primary"].value_counts()

create_bar_chart(
    vehicle_data,
    "Accidents by Vehicle Type",
    "Vehicle Type",
    "Number of Accidents",
    "vehicle_accidents.png",
    ["#2585FF", "#FF982E", "#19C978", "#A83DF0", "#F6BB36"]
)

print("5. Vehicle type chart created")


# ==========================================
# 6. HOURLY ACCIDENT ANALYSIS
# ==========================================

hour_data = (
    df.groupby("hour")
    .size()
    .reindex(range(24), fill_value=0)
)

fig, ax = plt.subplots(figsize=(8, 4.5))

ax.plot(
    hour_data.index,
    hour_data.values,
    color="#BD54FF",
    linewidth=2.5,
    marker="o",
    markersize=6,
    markerfacecolor="#E0A5FF",
    markeredgecolor="white"
)

ax.fill_between(
    hour_data.index,
    hour_data.values,
    color="#BD54FF",
    alpha=0.15
)

ax.set_title(
    "Hourly Accident Analysis",
    fontsize=14,
    pad=18
)

ax.set_xlabel("Hour of the Day")
ax.set_ylabel("Number of Accidents")

ax.set_xticks(range(0, 24, 2))

ax.grid(alpha=0.3)

ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)

finish_chart("hourly_accidents.png")

print("6. Hourly chart created")


# ==========================================
# 7. ROAD TYPE ANALYSIS
# ==========================================

road_type_data = df["road_type"].fillna("Unknown").value_counts()

create_bar_chart(
    road_type_data,
    "Road Type Accident Analysis",
    "Road Type",
    "Number of Accidents",
    "road_type_accidents.png",
    sns.color_palette("viridis", n_colors=len(road_type_data))
)

print("7. Road type chart created")


# ==========================================
# 8. ROAD SURFACE CONDITION ANALYSIS
# ==========================================

surface_data = (
    df["road_surface_condition"]
    .fillna("Unknown")
    .value_counts()
)

create_bar_chart(
    surface_data,
    "Road Surface Condition Analysis",
    "Road Surface Condition",
    "Number of Accidents",
    "road_surface_accidents.png",
    sns.color_palette("magma", n_colors=len(surface_data))
)

print("8. Road surface chart created")


# ==========================================
# 9. DRIVER AGE GROUP ANALYSIS
# ==========================================

age_data = (
    df["driver_age_group"]
    .fillna("Unknown")
    .value_counts()
)

create_bar_chart(
    age_data,
    "Driver Age Group Accident Analysis",
    "Driver Age Group",
    "Number of Accidents",
    "driver_age_accidents.png",
    sns.color_palette("cool", n_colors=len(age_data))
)

print("9. Driver age group chart created")


# ==========================================
# 10. COLLISION TYPE ANALYSIS
# ==========================================

collision_data = (
    df["collision_type"]
    .fillna("Unknown")
    .value_counts()
)

create_bar_chart(
    collision_data,
    "Collision Type Analysis",
    "Collision Type",
    "Number of Accidents",
    "collision_type_accidents.png",
    sns.color_palette("rocket", n_colors=len(collision_data))
)

print("10. Collision type chart created")


# ==========================================
# 11. DAY-WISE ACCIDENT ANALYSIS
# ==========================================

day_order = [
    "Monday",
    "Tuesday",
    "Wednesday",
    "Thursday",
    "Friday",
    "Saturday",
    "Sunday"
]

day_data = (
    df["day_of_week"]
    .fillna("Unknown")
    .value_counts()
    .reindex(day_order, fill_value=0)
)

create_bar_chart(
    day_data,
    "Day-Wise Accident Analysis",
    "Day of the Week",
    "Number of Accidents",
    "daywise_accidents.png",
    sns.color_palette("crest", n_colors=len(day_data))
)

print("11. Day-wise accident chart created")


# ==========================================
# COMPLETED
# ==========================================

print("\n===================================")
print("ALL 11 CHARTS CREATED SUCCESSFULLY")
print("===================================")

print("\nChart Location:")
print(CHART_PATH)