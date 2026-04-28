import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data.csv")

print(df.head())
print(df.info())
print(df.describe())
print(df.isnull().sum())


#BAR CHART: Comparing salaries by city.

df.groupby("CITY")["SALARY"].mean().plot(kind="bar", color="pink")
plt.title("Average Salary by City")
plt.xlabel("City")
plt.ylabel("Salary")
plt.tight_layout()
plt.show()

#HISTOGRAM: Seeing the salary distribution.

df["SALARY"].plot(kind="hist", bins=10, edgecolor="black" ,color="pink")
plt.title("Salary Distribution")
plt.xlabel("Salary")
plt.tight_layout()
plt.show()
