import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
df=pd.read_csv("D:\College Python\Covid 19 Assignment\covid19_analysis_dataset.csv")
#print(df)

#now perform a operation 
# 1 daily covid 19 cases 
#2 top 10 country based on total cases 
# total_cases= df.sort_values(by="total_cases", ascending=False)
# topten=df.head(10)


# top_10 = df["total_cases"].nlargest(10)

# print(top_10)


top_10 = df.nlargest(10, "total_cases")[["location", "total_cases"]]

# print(top_10)

# top_10 = df.nlargest(10, "total_cases")[["location", "total_cases"]]

# plt.figure(figsize=(12, 6))

# plt.plot(top_10["location"], top_10["total_cases"], marker='o')

# plt.xlabel("Country")
# plt.ylabel("Total Cases")
# plt.title("Top 10 Countries by Total COVID-19 Cases")

# plt.xticks(rotation=45)
# plt.grid(True)

# plt.show()
#print(top_10)

# plt.bar(top_10["location"], top_10["total_cases"])
# plt.show()