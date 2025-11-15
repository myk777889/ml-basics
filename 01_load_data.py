import pandas as pd

data = {
    "Age": [22, 25, 47, 52, 46],
    "Salary": [20000, 30000, 47000, 55000, 49000]
}

df = pd.DataFrame(data)

print("Dataset Loaded Successfully!")
print(df)