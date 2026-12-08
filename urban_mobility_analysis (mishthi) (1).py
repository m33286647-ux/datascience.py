"""
Urban Mobility Analytics — starter analysis script
IMPORTANT: The bundled workbook dataset is SIMULATED demonstration data.
Replace Raw_Data with a properly sourced real dataset before making real-world claims.
"""
import pandas as pd
import matplotlib.pyplot as plt

FILE = "Urban_Mobility_Analytics_Workbook.xlsx"
df = pd.read_excel(FILE, sheet_name="Raw_Data")

# Basic inspection and cleaning
print("Shape:", df.shape)
print(df.head())
print("Missing values:\n", df.isna().sum())

# Descriptive statistics
print(df[["Vehicle_Count", "Public_Transport_Count",
          "Average_Speed_kmph", "Congestion_Level_pct",
          "Travel_Time_per_10km_min"]].describe())

# Hourly and zone-level summaries
hourly = df.groupby("Hour").agg(
    avg_vehicles=("Vehicle_Count", "mean"),
    avg_speed=("Average_Speed_kmph", "mean"),
    avg_congestion=("Congestion_Level_pct", "mean"),
    avg_travel_time=("Travel_Time_per_10km_min", "mean")
).round(2)
print("\\nHourly summary:\\n", hourly)

zone = df.groupby("Zone").agg(
    total_vehicles=("Vehicle_Count", "sum"),
    total_public_transport=("Public_Transport_Count", "sum"),
    avg_congestion=("Congestion_Level_pct", "mean")
).round(2)
print("\\nZone summary:\\n", zone)

# Identify highest-volume hours
print("\\nTop 3 hours by average vehicle count:")
print(hourly.sort_values("avg_vehicles", ascending=False).head(3))

# Visualisation
hourly["avg_vehicles"].plot(kind="line", marker="o", title="Average vehicle count by hour")
plt.xlabel("Hour of day")
plt.ylabel("Average vehicle count")
plt.tight_layout()
plt.savefig("hourly_traffic_pattern.png", dpi=160)
plt.show()

zone["total_vehicles"].plot(kind="bar", title="Total vehicle count by zone")
plt.xlabel("Zone")
plt.ylabel("Total vehicles")
plt.tight_layout()
plt.savefig("vehicle_count_by_zone.png", dpi=160)
plt.show()

# Simple Python basics: list, dictionary, loop, condition, function
hours = list(hourly.index)
zone_dict = zone["total_vehicles"].to_dict()

def classify_congestion(value):
    if value >= 55:
        return "High"
    elif value >= 35:
        return "Moderate"
    return "Low"

df["Congestion_Category"] = df["Congestion_Level_pct"].apply(classify_congestion)
category_counts = {}
for category in df["Congestion_Category"]:
    category_counts[category] = category_counts.get(category, 0) + 1
print("\\nCongestion categories:", category_counts)
print("\\nZone dictionary:", zone_dict)

# Excel-style formulas to practise in Excel:
# =SUMIFS(F:F,E:E,"City Centre")
# =COUNTIFS(E:E,"City Centre",D:D,"No")
# =AVERAGEIFS(H:H,E:E,"City Centre")
# =IF(J2>=55,"High","Normal")
