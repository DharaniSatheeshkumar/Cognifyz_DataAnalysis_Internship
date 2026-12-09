import pandas as pd
from pathlib import Path

df = pd.read_csv(Path(__file__).parent / "Dataset.csv")
data = df.dropna(subset=["Cuisines"]).copy()
data["Cuisines"] = data["Cuisines"].apply(
    lambda x: ", ".join(
        sorted(set(c.strip() for c in x.split(",") if c.strip()))
    )
)
data["Cuisine_Count"] = data["Cuisines"].apply(
    lambda x: len(x.split(", "))
)
combinations = data[data["Cuisine_Count"] >= 2].copy()
cuisine_counts = combinations["Cuisines"].value_counts()

print("\nTop 10 Cuisine Combinations with More than One Restaurant")
print(cuisine_counts.head(10))
combinations["Aggregate rating"] = pd.to_numeric(
    combinations["Aggregate rating"], errors="coerce"
)

rated_data = combinations[
    combinations["Aggregate rating"] > 0
]
cuisine_ratings = rated_data.groupby("Cuisines").agg(
    Restaurant_Count=("Aggregate rating", "count"),
    Average_Rating=("Aggregate rating", "mean")
)
reliable_combinations = cuisine_ratings[
    cuisine_ratings["Restaurant_Count"] >= 20
]

print("\nTop 10 Cuisine Combinations by Average Rating (with at least 20 rated restaurants)")
print(
    reliable_combinations.sort_values(
        "Average_Rating", ascending=False
    ).head(10).round(2)
)