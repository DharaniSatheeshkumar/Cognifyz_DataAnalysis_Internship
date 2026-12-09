import pandas as pd

df = pd.read_csv("Dataset.csv")
print("\nDataset Overview")

print("\n1.Dataset Shape:")
print(df.shape)

print("\n2.Column Names:")
print(df.columns.tolist())

print("\n3.First 5 Records:")
print(df.head())

print("\n4.Dataset Information:")
print(df.info())

print("\n5.Missing Values:")
print(df.isnull().sum())

print("\nDuplicate Records:")
print(df.duplicated().sum())

print("\nOverall statistical summary of the dataset:\n")
print(df.describe(include="all"))