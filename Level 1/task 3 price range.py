import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("Dataset.csv")

price_data = df["Price range"].dropna()
price_counts = price_data.value_counts().sort_index()
price_percentages = (price_counts / len(price_data)) * 100

print("Price Range Distribution of the restaurants:")
for price, count in price_counts.items():
    print(f"Price Range {price}: {count} restaurants ({price_percentages[price]:.2f}%)")

plt.figure(figsize=(8, 5))
price_counts.plot(kind="bar")

plt.title("Restaurant Distribution by Price Range")
plt.xlabel("Price Range")
plt.ylabel("Number of Restaurants")
plt.xticks(rotation=0)

plt.tight_layout()
plt.savefig("price_range_distribution.png", dpi=300)
plt.show()