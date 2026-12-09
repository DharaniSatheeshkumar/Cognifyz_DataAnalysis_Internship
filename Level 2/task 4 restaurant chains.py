import pandas as pd
from pathlib import Path

df = pd.read_csv(Path(__file__).parent / "Dataset.csv")

chain_counts = df["Restaurant Name"].value_counts()
chains = chain_counts[chain_counts > 1]

print("Top 10 Restaurant Chains with More than One Branch")
print(chains.head(10))

chain_data = df[df["Restaurant Name"].isin(chains.index)].copy()

chain_data["Aggregate rating"] = pd.to_numeric(
    chain_data["Aggregate rating"], errors="coerce"
)
chain_data["Votes"] = pd.to_numeric(
    chain_data["Votes"], errors="coerce"
)

chain_analysis = chain_data.groupby("Restaurant Name").agg(
    Restaurant_Count=("Restaurant Name", "count"),
    Rated_Restaurants=("Aggregate rating", lambda x: (x > 0).sum()),
    Average_Rating=(
        "Aggregate rating",
        lambda x: x[x > 0].mean()
    ),
    Total_Votes=("Votes", "sum"),
    Average_Votes=("Votes", "mean")
)

reliable_chains = chain_analysis[
    chain_analysis["Rated_Restaurants"] >= 2
]

print("\nTop 10 Chains by Average Rating")
print(
    reliable_chains.sort_values(
        "Average_Rating", ascending=False
    ).head(10).round(2)
)

print("\nTop 10 Chains by Total Votes")
print(
    chain_analysis.sort_values(
        "Total_Votes", ascending=False
    ).head(10).round(2)
)

print("\nTop 10 Chains by Average Votes per Restaurant")
print(
    chain_analysis.sort_values(
        "Average_Votes", ascending=False
    ).head(10).round(2)
)