import pandas as pd

df = pd.read_csv("Dataset.csv")
df = df.dropna(subset=["Cuisines"])

cuisines = df["Cuisines"].str.split(",").explode().str.strip()
top_cuisines = cuisines.value_counts().head(3)
percentage = (top_cuisines / 9551) * 100

print("Top 3 Cuisines in the dataset:")
for cuisine, count in top_cuisines.items():
    print(f"{cuisine}: {count} restaurants ({percentage[cuisine]:.2f}%)")