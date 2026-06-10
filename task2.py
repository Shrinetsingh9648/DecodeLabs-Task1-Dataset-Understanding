import pandas as pd

# Load Dataset
df = pd.read_csv("Titanic-Dataset.csv")

print("=" * 50)
print("DATA CLEANING AND PREPROCESSING")
print("=" * 50)

print("\nMISSING VALUES BEFORE CLEANING")
print(df.isnull().sum())

print("\nDUPLICATE ROWS BEFORE CLEANING")
print(df.duplicated().sum())

# Fill Missing Age Values
df["Age"] = df["Age"].fillna(df["Age"].median())

# Fill Missing Embarked Values
df["Embarked"] = df["Embarked"].fillna(
    df["Embarked"].mode()[0]
)

# Fill Missing Cabin Values
df["Cabin"] = df["Cabin"].fillna(
    "Unknown"
)

# Remove Duplicate Rows
df.drop_duplicates(inplace=True)

print("\nMISSING VALUES AFTER CLEANING")
print(df.isnull().sum())

print("\nDUPLICATE ROWS AFTER CLEANING")
print(df.duplicated().sum())

print("\nFINAL DATASET SHAPE")
print(df.shape)

# Save Cleaned Dataset
df.to_csv(
    "cleaned_titanic.csv",
    index=False
)

print("\nCleaned Dataset Saved Successfully")