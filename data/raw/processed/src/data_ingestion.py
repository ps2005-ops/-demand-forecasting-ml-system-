import pandas as pd

def load_data(path="data/raw/sales.csv"):
    df = pd.read_csv(path, parse_dates=["date"])
    df["day"] = df["date"].dt.day
    df["month"] = df["date"].dt.month
    df["year"] = df["date"].dt.year
    return df

if __name__ == "__main__":
    df = load_data()
    df.to_csv("data/processed/processed.csv", index=False)