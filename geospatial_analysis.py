"""Geospatial Data Analysis - find high-demand, low-presence areas for expansion."""
import pandas as pd
import matplotlib.pyplot as plt

# 1. Sample sales data (city, lat, lon, sales in $K, existing stores)
data = [
    ("New York", 40.71, -74.01, 2100, 6), ("Los Angeles", 34.05, -118.24, 1900, 5),
    ("Chicago", 41.88, -87.63, 1500, 4), ("Houston", 29.76, -95.37, 1450, 1),
    ("Phoenix", 33.45, -112.07, 1100, 1), ("Philadelphia", 39.95, -75.17, 1000, 3),
    ("San Antonio", 29.42, -98.49, 900, 1), ("San Diego", 32.72, -117.16, 950, 2),
    ("Dallas", 32.78, -96.80, 1350, 1), ("Seattle", 47.61, -122.33, 1050, 2),
    ("Denver", 39.74, -104.99, 800, 1), ("Boston", 42.36, -71.06, 1150, 3),
    ("Atlanta", 33.75, -84.39, 1250, 1), ("Miami", 25.76, -80.19, 1200, 2),
    ("Detroit", 42.33, -83.05, 700, 2), ("Minneapolis", 44.98, -93.27, 650, 2),
    ("Portland", 45.52, -122.68, 600, 1), ("Las Vegas", 36.17, -115.14, 850, 1),
    ("Nashville", 36.16, -86.78, 750, 0), ("Charlotte", 35.23, -80.84, 800, 0),
]
df = pd.DataFrame(data, columns=["city", "lat", "lon", "sales_k", "stores"])
df.to_csv("sales_data.csv", index=False)

# 2. Demand gap = sales per existing store (high = underserved)
df["sales_per_store"] = df["sales_k"] / (df["stores"] + 1)
top3 = df.sort_values("sales_per_store", ascending=False).head(3)
print("Top 3 expansion locations:")
print(top3[["city", "sales_k", "stores", "sales_per_store"]].to_string(index=False))
top3.to_csv("top3_expansion.csv", index=False)

# 3. Map: bubble size = sales, color = sales per store
fig, ax = plt.subplots(figsize=(12, 7))
sc = ax.scatter(df["lon"], df["lat"], s=df["sales_k"] / 4, c=df["sales_per_store"],
                cmap="YlOrRd", alpha=0.75, edgecolors="black")
ax.scatter(top3["lon"], top3["lat"], s=top3["sales_k"] / 4 + 250, facecolors="none",
           edgecolors="blue", linewidths=2.5, label="Recommended new store")
for _, r in top3.iterrows():
    ax.annotate(r["city"], (r["lon"], r["lat"]), xytext=(8, 10),
                textcoords="offset points", fontweight="bold", color="blue")
plt.colorbar(sc, label="Sales per store ($K) - higher = more underserved")
ax.set_title("Expansion Analysis: 3 New Store Locations")
ax.set_xlabel("Longitude"); ax.set_ylabel("Latitude"); ax.legend()
plt.tight_layout()
plt.savefig("expansion_map.png", dpi=150)
print("Saved expansion_map.png")
