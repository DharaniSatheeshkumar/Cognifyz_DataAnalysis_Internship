import pandas as pd

df = pd.read_csv("Dataset.csv")

city_counts = df.dropna(subset=["City"]).groupby("City")["Restaurant ID"].count()
highest_city = city_counts.idxmax()
highest_count = city_counts.max()
print("City with the highest number of restaurants:")
print(f"{highest_city}: {highest_count} restaurants")

city_ratings = df.dropna(subset=["City", "Aggregate rating"]).groupby("City")["Aggregate rating"].mean()
print("\nAverage rating for each city:")
print(city_ratings)

highest_rated_city = city_ratings.idxmax()
highest_rating = city_ratings.max()
print("\nCity with the highest average rating:")
print(f"{highest_rated_city}: {highest_rating:.2f}")
