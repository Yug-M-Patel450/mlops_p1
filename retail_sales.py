import pandas as pd

df = pd.read_csv("retail_sales.csv")

print("Original Dataset:")
print(df.head())

print("\nDataset Shape:")
print(df.shape)

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Records:")
print(df.duplicated().sum())

df.drop_duplicates(inplace=True)

for col in df.select_dtypes(include="number").columns:
    df[col] = df[col].fillna(df[col].median())

for col in df.select_dtypes(include="object").columns:
    df[col] = df[col].fillna(df[col].mode()[0])

print("\nPreprocessed Dataset:")
print(df.head())

df.to_csv("retail_sales_cleaned.csv", index=False)

print("\nPreprocessing completed successfully!")