import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler

# 1️⃣ Load Dataset
df = pd.read_csv("data/raw_dataset.csv")
print("=== Original Data ===")
print(df, "\n")

# 2️⃣ Handle Missing Values
print("=== Handling Missing Values ===")
missing_before = df.isnull().sum()
print("Missing values before:\n", missing_before, "\n")

# Fill missing values
df['age'].fillna(df['age'].mean(), inplace=True)
df['income'].fillna(df['income'].mean(), inplace=True)
df['city'].fillna('Unknown', inplace=True)

missing_after = df.isnull().sum()
print("Missing values after:\n", missing_after, "\n")

# 3️⃣ Fix Data Type Inconsistencies
print("=== Fixing Data Types ===")
print("Data types before:\n", df.dtypes, "\n")
df['age'] = df['age'].astype(int)
df['income'] = df['income'].astype(float)
print("Data types after:\n", df.dtypes, "\n")

# 4️⃣ Remove Duplicates
print("=== Removing Duplicates ===")
duplicates_before = df.duplicated().sum()
print(f"Number of duplicate rows before: {duplicates_before}")
df.drop_duplicates(inplace=True)
duplicates_after = df.duplicated().sum()
print(f"Number of duplicate rows after: {duplicates_after}\n")

# 5️⃣ Normalization / Standardization
print("=== Normalization / Standardization ===")
scaler = StandardScaler()
numeric_cols = ['age', 'income']
print("Before standardization:\n", df[numeric_cols], "\n")
df[numeric_cols] = scaler.fit_transform(df[numeric_cols])
print("After standardization:\n", df[numeric_cols], "\n")

# 6️⃣ Feature Engineering
print("=== Feature Engineering ===")
df['income_per_age'] = df['income'] / (df['age'] + 1e-5)
print("New feature 'income_per_age':\n", df[['age', 'income', 'income_per_age']], "\n")

# 7️⃣ Save Cleaned Data
df.to_csv("data/cleaned_dataset.csv", index=False)
print("✅ Cleaned dataset saved to data/cleaned_dataset.csv")
