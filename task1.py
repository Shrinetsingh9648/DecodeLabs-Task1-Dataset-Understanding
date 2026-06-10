
import pandas as pd

# Load Dataset
df = pd.read_csv("Titanic-Dataset.csv")

print("=" * 50)
print("TITANIC DATASET UNDERSTANDING")
print("=" * 50)

print("\nFIRST 5 RECORDS")
print(df.head())

print("\nLAST 5 RECORDS")
print(df.tail())

print("\nDATASET SHAPE")
print(df.shape)

print("\nTOTAL ROWS:", df.shape[0])
print("TOTAL COLUMNS:", df.shape[1])

print("\nCOLUMN NAMES")
print(df.columns.tolist())

print("\nDATA TYPES")
print(df.dtypes)

print("\nDATASET INFO")
df.info()

print("\nMISSING VALUES")
print(df.isnull().sum())

print("\nNUMERICAL SUMMARY")
print(df.describe())

print("\nDATASET UNDERSTANDING COMPLETED")