from fastapi import FastAPI
import pickle
import pandas as pd

app = FastAPI()

with open("models/model.pkl", "rb") as f:
    model = pickle.load(f)

@app.post("/predict")
def predict(store: int, item: int, day: int, month: int, year: int):
    data = pd.DataFrame([[store, item, day, month, year]],
        columns=["store", "item", "day", "month", "year"])
    prediction = model.predict(data)[0]
    return {"predicted_sales": round(prediction, 2)}