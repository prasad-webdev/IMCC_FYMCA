import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


#Load the dataset
crashes = sns.load_dataset("car_crashes")
print("---------- Dataset Loaded Successfully ----------")


#1. Create a NumPy array of total crashes from the dataset.
total_crashes_np = crashes["total"].to_numpy()
print("Numpy Array - total crashes (first 5 values):\n", total_crashes_np[:5])
print("----------------------------------------------------")


#2. Create a Series for alcohol-related crashes (alcohol).
alcohol_series = pd.Series(crashes["alcohol"])
print("Alcohol series (first 5 values):\n", alcohol_series.head())
print("----------------------------------------------------")


# 3. Check for missing values and fill missing entries in not_distracted using the column mean.
missing_not_distracted = crashes["not_distracted"].isna().sum()
mean_not_distracted = crashes["not_distracted"].mean()
crashes["not_distracted"] = crashes["not_distracted"].fillna(mean_not_distracted)
print("Missing values in 'not distracted' : ", missing_not_distracted)
print("Filled missing values with mean : ", mean_not_distracted)
print("----------------------------------------------------")


# 4. Select all rows where speeding rate is greater than median. 
speeding_median = crashes["speeding"].median()
high_speeding = crashes[crashes["speeding"] > speeding_median]
print("Rows where speeding > median (First 5 rows) : \n", high_speeding.head())
print("----------------------------------------------------")   


# 5. Plot a scatter plot of alcohol vs speeding.
print("Scatter plot of Alcohol vs Speeding crashes:")
plt.figure(figsize=(8, 6))
plt.scatter(crashes["alcohol"], crashes["speeding"])
plt.xlabel("Alcohol-related Crashes (%)")
plt.ylabel("Speeding Rate (%)")
plt.title("Scatter Plot of Alcohol vs Speeding Crashes")
plt.grid(True)
plt.show()


# 6. Bar graph of top 10 states by total crashes
top_10 = crashes.sort_values(by="total", ascending=False).head(10)
plt.figure(figsize=(10, 6))
plt.bar(top_10["abbrev"], top_10["total"], color="steelblue", edgecolor="black")
plt.xlabel("State")
plt.ylabel("Total Crashes (per billion miles)")
plt.title("Top 10 States by Total Car Crashes")
plt.grid(axis="y", linestyle="--", alpha=0.6)
plt.tight_layout()
plt.show()

