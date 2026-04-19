import pandas as pd
import numpy as np
import random

names = ["Aarav", "Vivaan", "Aditya", "Vihaan", "Arjun", "Reyansh", "Ayaan", "Krishna",
         "Ishaan", "Shaurya", "Ananya", "Diya", "Siya", "Ira", "Myra", "Sara", "Aadhya"]

def random_name():
    return random.choice(names) + " " + random.choice(["Sharma","Verma","Gupta","Singh","Kumar","Yadav"])

data = []

for i in range(1, 1001):
    eng = random.randint(20, 100)
    math = random.randint(20, 100)
    sci = random.randint(20, 100)
    sst = random.randint(20, 100)
    hindi = random.randint(20, 100)

    total = eng + math + sci + sst + hindi
    percentage = total / 5

    result = "Pass" if percentage >= 33 else "Fail"

    data.append([i, random_name(), 10, eng, math, sci, sst, hindi, total, percentage, result])

df = pd.DataFrame(data, columns=[
    "Roll_No","Name","Class","English","Math","Science","Social_Science","Hindi",
    "Total","Percentage","Result"
])

df.to_csv("dataset/marksheet.csv", index=False)

print("Dataset created with 1000 students!")