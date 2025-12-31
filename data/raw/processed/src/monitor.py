import pandas as pd
import pickle
import numpy as np

df = pd.read_csv("data/processed/processed.csv")

with open("models/model.pkl", "rb") as f:
    model = pickle.load(f)

preds = model.predict(df[["store", "item", "day", "month", "year"]])

drift = np.abs(preds.mean() - df["sales"].mean())
print(f"Data drift metric: {drift}")