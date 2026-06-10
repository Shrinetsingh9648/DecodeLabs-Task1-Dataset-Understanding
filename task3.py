import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load Dataset
df = pd.read_csv("Titanic-Dataset.csv")

print("=" * 50)
print("EXPLORATORY DATA ANALYSIS")
print("=" * 50)

print("\nSTATISTICAL SUMMARY")
print(df.describe())

# Survival Rate
survival_rate = df["Survived"].mean() * 100

print(
    f"\nOverall Survival Rate: {survival_rate:.2f}%"
)

print("\nSURVIVAL BY GENDER")
print(
    df.groupby("Sex")["Survived"].mean()
)

print("\nSURVIVAL BY PASSENGER CLASS")
print(
    df.groupby("Pclass")["Survived"].mean()
)

# ==========================
# GRAPH 1
# ==========================

plt.figure(figsize=(6,4))

sns.barplot(
    x="Sex",
    y="Survived",
    data=df
)

plt.title("Survival Rate By Gender")

plt.show()

# ==========================
# GRAPH 2
# ==========================

plt.figure(figsize=(6,4))

sns.barplot(
    x="Pclass",
    y="Survived",
    data=df
)

plt.title(
    "Survival Rate By Passenger Class"
)

plt.show()

# ==========================
# GRAPH 3
# ==========================

plt.figure(figsize=(6,4))

plt.hist(
    df["Age"].dropna(),
    bins=20
)

plt.title("Age Distribution")

plt.xlabel("Age")
plt.ylabel("Count")

plt.show()

print("\nEDA COMPLETED SUCCESSFULLY")