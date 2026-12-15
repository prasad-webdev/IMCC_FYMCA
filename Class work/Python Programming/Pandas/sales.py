import pandas as pd
df = pd.read_csv('sales.csv')
print(df)

print("------------------------------------------------------")
print(df.head())  # Display the first 5 rows of the DataFrame


print("------------------------------------------------------")
print(df.tail())  # Display the last 5 rows of the DataFrame


print("------------------------------------------------------")
print(df.info())  # Display information about the DataFrame, including data types and non-null counts


print("------------------------------------------------------")
print(df.describe())  # Display summary statistics for numerical columns in the DataFrame


print("------------------------------------------------------")
print(df.shape)  # Display the number of rows and columns in the DataFrame


print("------------------------------------------------------")
print(df["Category"].unique())  # Display the unique values in the 'category' column


print("------------------------------------------------------")
print(df["Category"].value_counts())  # Display the count of each unique value in the 'category' column


print("------------------------------------------------------")
result = df[(df['Category'] == 'Electronics') & (df['Price'] > 100)]
print(result)  # Display the filtered DataFrame with Electronics category and Price greater than 100


print("------------------------------------------------------")
data = {
    "Name": ['Rohan', 'Sita', 'Amit', 'Priya'],
    "Marks": [85, 90, 90, 92],
    "Attendance": [72, 56, None, None]
}
df = pd.DataFrame(data)
print(df)  # Display the new DataFrame created from the dictionary


print("------------------------------------------------------")
print(df.isnull().sum())


print("------------------------------------------------------")
cleaned_df = df.dropna()  # Drop rows with missing values
print(cleaned_df)  # Display the cleaned DataFrame without missing values


print("------------------------------------------------------")
df["Marks"] = df["Marks"].fillna(df["Marks"].mean())  # Fill missing values in 'Marks' column with the mean
df["Attendance"] = df["Attendance"].fillna(df["Attendance"].mean())  # Fill missing values in 'Attendance' column with the mean
print(df)  # Display the DataFrame after filling missing values in 'Marks' column


print("------------------------------------------------------")
print(df.duplicated())  # Check for duplicate rows in the DataFrame


print("------------------------------------------------------")
print(df.drop_duplicates())  # Remove duplicate rows from the DataFrame




##  DATA TRANSFORMATION  ##
print("-----DATA TRANSFORMATION-----")

import pandas as pd
df = pd.read_csv('sales.csv')
print(df)
print("------------------------------------------------------")


df["Revenue"] = df["Price"] * df["Quantity"]
print(df)  # Display the DataFrame with the new 'Revenue' column
print("------------------------------------------------------")


df["Price_Category"] = df["Price"].apply(
    lambda x: "Premium" if x > 100
      else "medium" if x > 50 
      else "Budget")
print(df[["Product",
          "Price",
          "Price_Category"
]])  # Display the DataFrame with the new 'Price_Category' column
print("------------------------------------------------------")


df["Discount"] = df["Price"] * 0.50
df["discounted_Price"] = df["Price"] - df["Discount"]
print(df[["Product",
          "Price",
          "Discount",
          "discounted_Price"
]])  # Display the DataFrame with the new 'Discount' and 'discounted_Price' columns
print("------------------------------------------------------")


disc_rates = {
    "Electronics": 0.10,
    "Furniture": 0.15,
    "Office Supplies": 0.15,
    "Stationary": 0.05
}
df["Discount_Rate"] = df["Category"].map(disc_rates)  
df["Final_Price"] = df["Price"] - (df["Price"] * df["Discount_Rate"])
print(df[[
    "Product",
    "Category",
    "Price",
    "Discount_Rate",
    "Final_Price"
]])  # Display the DataFrame with the new 'Discount_Rate' column



#### Grouping and Aggregation ####
print("-----Grouping and Aggregation-----")

category_sales = df.groupby("Category")["Revenue"].sum().reset_index()
print(category_sales)  # Display the total revenue for each category
print("------------------------------------------------------")


category_qty = df.groupby("Category")["Quantity"].sum().reset_index()
print(category_qty)  # Display the total quantity sold for each category
print("------------------------------------------------------")


category_report = df.groupby("Category").agg(
    Total_Order = ("OrderID", "count"),
    Total_Quantity = ("Quantity", "sum"),
    Total_Revenue = ("Revenue", "sum"),
    Average_Order = ("Revenue", "mean"),
    Average_unit_Price = ("Price", "mean")
).reset_index()
print(category_report.round(2))  # Display the aggregated report for each category
print("------------------------------------------------------")

 
print("Total Revenue :",df["Revenue"].sum())  # Display the total revenue across all categories
print("Total Quantity Sold :",df["Quantity"].sum())  # Display the total quantity sold across all categories4
print("Average Revenue Per Order :",df["Revenue"].mean())  # Display the average revenue per order across all categories
print("Average Unit Price :",df["Price"].mean())  # Display the average unit price across all categories
print("Highest Order Revenue :",df["Revenue"].max())  # Display the highest order revenue across all categories
print("Lowest Order Revenue :",df["Revenue"].min())  # Display the lowest order revenue across all categories
print("Total Orders :",df["OrderID"].nunique())  # Display the total number of unique orders across all categories

print("-------------------------------------------------------")