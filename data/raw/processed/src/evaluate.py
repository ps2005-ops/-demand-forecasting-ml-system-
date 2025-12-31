import pandas as pd
import pickle
from sklearn.metrics import mean_absolute_error

df = pd.read_csv("data/processed/processed.csv")

X = df[["store", "item", "day", "month", "year"]]
y = df["sales"]

with open("models/model.pkl", "rb") as f:
    model = pickle.load(f)

preds = model.predict(X)
mae = mean_absolute_error(y, preds)

print(f"MAE: {mae}")