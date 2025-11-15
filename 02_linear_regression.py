import pandas as pd
from sklearn.linear_model import LinearRegression

data = {
    "Experience": [1, 2, 3, 4, 5],
    "Salary": [25000, 30000, 35000, 45000, 50000]
}

df = pd.DataFrame(data)

X = df[["Experience"]]
y = df["Salary"]

model = LinearRegression()
model.fit(X, y)

print("Model trained successfully!")
print("Coefficient:", model.coef_)
print("Intercept:", model.intercept_)

prediction = model.predict([[3.5]])
print("Predicted Salary for 3.5 years experience:", prediction[0])