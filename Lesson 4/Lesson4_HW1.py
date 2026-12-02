import pandas as pd

data = pd.read_csv("Titanic.csv")

print(data.groupby(["Sex", "Pclass"])["Fare"].mean())

died = data.loc[data["Survived"] == 0]
print(died.groupby("Sex")["Age"].mean())
print(died.groupby("Sex")["Age"].median())