#calculate the average of Math, Science, and English scores for each student
df ["Average"] = df[["Math", "Science", "English"]].mean(axis=1)
print(df)