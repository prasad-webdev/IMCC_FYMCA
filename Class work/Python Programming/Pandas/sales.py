import pandas as pd
df = pd.read_csv('sales.csv')
print(df)


print(df.head())  # Display the first 5 rows of the DataFrame
print(df.tail())  # Display the last 5 rows of the DataFrame
print(df.info())  # Display information about the DataFrame, including data types and non-null counts
print(df.describe())  # Display summary statistics for numerical columns in the DataFrame
print(df.shape)  # Display the number of rows and columns in the DataFrame
print(df["Category"].unique())  # Display the unique values in the 'category' column