import matplotlib.pyplot as plt

top_10 = df.nlargest(10, "total_cases")[["location", "total_cases"]]

plt.figure(figsize=(12, 6))

plt.plot(top_10["location"], top_10["total_cases"], marker='o')

plt.xlabel("Country")
plt.ylabel("Total Cases")
plt.title("Top 10 Countries by Total COVID-19 Cases")

plt.xticks(rotation=45)
plt.grid(True)

plt.show()