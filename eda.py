import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/salary_data.csv")

plt.scatter(df['YearsExperience'], df['Salary'])
plt.xlabel("Experience")
plt.ylabel("Salary")
plt.title("Experience vs Salary")
plt.show()