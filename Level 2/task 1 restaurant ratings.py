import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

df = pd.read_csv(Path(__file__).parent / "Dataset.csv")
ratings = df["Aggregate rating"].dropna()

rating_ranges = pd.cut(
    ratings,
    bins=[0, 1, 2, 3, 4, 5],
    labels=["0–<1", "1–<2", "2–<3", "3–<4", "4–5"],
    right=False,
    include_lowest=True
)
rating_counts = rating_ranges.value_counts().sort_index()

print("RESTAURANT RATINGS DISTRIBUTION")
print(rating_counts)

most_common_range = rating_counts.idxmax()
print("\nMost Common Rating Range:", most_common_range)

average_votes = df["Votes"].mean()
print("\nAverage Number of Votes:", round(average_votes, 2))

rating_counts.plot(kind="bar", figsize=(8, 5))

plt.title("Distribution of Restaurant Ratings")
plt.xlabel("Rating Range")
plt.ylabel("Number of Restaurants")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("task 1 restaurant ratings.png")
plt.show()