import pandas as pd

df = pd.read_csv("data/raw/Mutual_fund Data.csv")

print("Unique AMCs:")
print(df["AMC"].nunique())

print("\nAMCs:")
print(df["AMC"].unique())

print("\nCategories:")
print(df["Category"].unique())

print("\nRisk Grades:")
print(df["Risk"].unique())

print("\nData Quality:")
print(df.isnull().sum())