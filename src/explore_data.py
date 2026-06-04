import pandas as pd

df = pd.read_csv("data/Amazon_bestsellers_items_2025.csv")

print("=" * 50)
print("DATASET SHAPE")
print("=" * 50)
print(df.shape)

print("\n")

print("=" * 50)
print("DATASET INFO")
print("=" * 50)
print(df.info())

print("\n")

print("=" * 50)
print("FIRST 5 ROWS")
print("=" * 50)
print(df.head())

print("\n")

print("=" * 50)
print("MISSING VALUES")
print("=" * 50)
print(df.isnull().sum())

print("\n")
print("=" * 50)
print("DESCRIPTIVE STATISTICS")
print("=" * 50)
print(df.describe())

print("\n")
print("=" * 50)
print("COUNTRY DISTRIBUTION")
print("=" * 50)
print(df["country"].value_counts())

print("\n")
print("=" * 50)
print("DUPLICATES")
print("=" * 50)
print(df.duplicated().sum())