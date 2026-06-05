import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# -----------------------------
# STEP 1: Create Dataset
# -----------------------------
data = {
    "PassengerId": [892, 893, 894, 895, 896, 897, 898, 899, 900, 901,
                    902, 903, 904, 905, 906, 907, 908, 909, 910, 911,
                    912, 913, 914, 915, 916, 917, 918, 919, 920, 921, 922],
    "Survived": [0, 1, 0, 0, 1, 0, 1, 0, 1, 0,
                 0, 0, 1, 0, 1, 1, 0, 0, 1, 1,
                 0, 0, 1, 0, 1, 0, 1, 0, 0, 0, 0]
}

df = pd.DataFrame(data)

print("\nInitial Dataset:")
print(df)


# -----------------------------
# STEP 2: Check Missing Values
# -----------------------------
print("\nMissing Values:")
print(df.isnull().sum())


# -----------------------------
# STEP 3: Data Type Conversion
# -----------------------------
df["PassengerId"] = df["PassengerId"].astype(int)
df["Survived"] = df["Survived"].astype(int)

print("\nData Types:")
print(df.dtypes)


# -----------------------------
# STEP 4: Validate Data
# -----------------------------
print("\nUnique values in Survived column:")
print(df["Survived"].unique())


# -----------------------------
# STEP 5: Check Duplicates
# -----------------------------
print("\nDuplicate Rows:", df.duplicated().sum())


# -----------------------------
# STEP 6: Basic Statistics
# -----------------------------
print("\nStatistical Summary:")
print(df.describe())


# -----------------------------
# STEP 7: Visualization (Optional but good for marks)
# -----------------------------
plt.figure(figsize=(5,3))
sns.countplot(x=df["Survived"])
plt.title("Survival Count")
plt.show()

plt.figure(figsize=(6,3))
sns.boxplot(x=df["PassengerId"])
plt.title("PassengerId Distribution")
plt.show()


# -----------------------------
# STEP 8: Save Clean Dataset
# -----------------------------
df.to_csv("cleaned_passenger_data.csv", index=False)

print("\nCleaned dataset saved successfully!")