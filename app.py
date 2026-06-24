import pickle
import numpy as np
import pandas as pd   # 👈 ADD THIS

model = pickle.load(open("models/model.pkl", "rb"))

exp = float(input("Enter Experience: "))

prediction = model.predict(pd.DataFrame([[exp]], columns=['YearsExperience']))

print("Predicted Salary:", prediction[0])