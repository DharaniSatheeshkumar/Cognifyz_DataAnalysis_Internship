import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("Dataset.csv")
delivery_data = df.dropna(subset=["Has Online delivery"])
delivery_counts = delivery_data["Has Online delivery"].value_counts()
delivery_percentages = (delivery_counts / len(delivery_data)) * 100

print("Online Delivery Status Distribution of the restaurants:")

for status, percentage in delivery_percentages.items():
    print(f"{status}: {percentage:.2f}%")

rating_data = df.dropna(subset=["Has Online delivery", "Aggregate rating"])
average_ratings = rating_data.groupby("Has Online delivery")["Aggregate rating"].mean()
print("\nAverage Ratings by Online Delivery Status:")
for status, rating in average_ratings.items():
    print(f"{status}: {rating:.2f}")
    
#Graphical representation of the online delivery distribution and average ratings for better understanding
plt.figure(figsize=(7, 5))
delivery_percentages.plot(kind="bar")

plt.title("Percentage of Restaurants Offering Online Delivery")
plt.xlabel("Online Delivery")
plt.ylabel("Percentage (%)")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("online_delivery_distribution.png")
plt.show()

plt.figure(figsize=(7, 5))
average_ratings.plot(kind="bar")

plt.title("Average Ratings: With and Without Online Delivery")
plt.xlabel("Online Delivery")
plt.ylabel("Average Rating")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("online_delivery_rating_comparison.png")
plt.show()