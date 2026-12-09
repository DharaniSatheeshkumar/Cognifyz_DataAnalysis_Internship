import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

df = pd.read_csv(Path(__file__).parent / "Dataset.csv")
geo_data = df.dropna(subset=["Longitude", "Latitude"])
geo_data = geo_data[
    (geo_data["Longitude"] != 0) &
    (geo_data["Latitude"] != 0)
]
geo_data = geo_data[
    geo_data["Longitude"].between(-180, 180) &
    geo_data["Latitude"].between(-90, 90)
]
plt.figure(figsize=(10, 7))
plt.scatter(
    geo_data["Longitude"],
    geo_data["Latitude"],
    alpha=0.4,
    s=10
)
plt.title("Geographic Distribution of Restaurants")
plt.xlabel("Longitude")
plt.ylabel("Latitude")
plt.tight_layout()
plt.savefig(
    Path(__file__).parent / "task 3 geographic analysis.png"
)
plt.show()
#The following code prints the top 10 cities with the highest restaurant concentration
print("Top 10 Cities with the Highest Restaurant Concentration")
if "City" in geo_data.columns:
    print(geo_data["City"].value_counts().head(10))