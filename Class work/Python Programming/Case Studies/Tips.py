import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns



#Load the dataset
tips = sns.load_dataset("tips")
print("----------------------------------------------------")


# 1. Extract total_bill and tip as NumPy arrays. 
total_bill_np = tips["total_bill"].to_numpy()
tip_np = tips["tip"].to_numpy()
print("Numpy Array - total_bill:\n", total_bill_np)
print("----------------------------------------------------")
print("Numpy Array - tip:\n", tip_np)
print("----------------------------------------------------")


#2. Detect missing values in tip and total_bill.
missing_total_bill = tips["total_bill"].isna().sum()
missing_tip = tips["tip"].isna().sum()
print("Missing values in total_bill:", missing_total_bill)
print("Missing values in tip:", missing_tip)  
print("----------------------------------------------------")  


#3. Fill missing tip with the median. 
median_tip = tips["tip"].median()
tips["tip"] = tips["tip"].fillna(median_tip)
print("Median tip value:", median_tip)
print("Missing values in tip after filling:", tips["tip"].isna().sum())
print("----------------------------------------------------")


#4. Rank customers by tip percentage. 
tips["tip_percentage"] = (tips["tip"] / tips["total_bill"]) * 100
tips["tip_rank"] = tips["tip_percentage"].rank(ascending=False)
print("Top 5 Ranked Customers by Tip Percentage:\n", tips[["total_bill", "tip", "tip_percentage", "tip_rank"]].head())
print("----------------------------------------------------")


#5. Scatter plot: total bill vs tip.
plt.figure(figsize=(8, 6))
plt.scatter(tips["total_bill"], tips["tip"])
plt.xlabel("Total Bill($)")
plt.ylabel("Tip($)")
plt.title("Scatter Plot of Total Bill vs Tip")
plt.grid()  
plt.show()