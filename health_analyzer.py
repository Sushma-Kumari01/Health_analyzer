import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
#Create Health Dataset
data = {
    "Name": ["Aman", "Riya", "Rahul", "Neha", "Karan"],
    "Age": [22, 21, 23, 22, 24],
    "Height_cm": [170, 160, 175, 158, 180],
    "Weight_kg": [70, 60, 71, 55, 80],
    "Steps_per_day": [15000, 7000, 12000, 8000, 3200],
    "Calories_burned": [250, 180, 350, 150, 120]
}

df = pd.DataFrame(data)

#BMI Calculation
df["Height_m"] = df["Height_cm"] / 100
df["BMI"] = df["Weight_kg"] / (df["Height_m"] ** 2)


#BMI Category
def bmi_category(bmi):
    if bmi < 18.5:
        return "Underweight"
    elif bmi < 25:
        return "Normal"
    elif bmi < 30:
        return "Overweight"
    else:
        return "Obese"

df["Health_Status"] = df["BMI"].apply(bmi_category)

#Health Summary
print("HEALTH DATA ")
print(df)

print("\nAverage BMI:", np.mean(df["BMI"]))
print("Average Steps per Day:", np.mean(df["Steps_per_day"]))
print("Average Calories Burned:", np.mean(df["Calories_burned"]))

