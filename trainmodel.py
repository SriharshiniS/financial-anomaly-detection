import pandas as pd
from sklearn.ensemble import IsolationForest
import pickle

df = pd.read_csv("data/transactions.csv")

X = df.drop("transaction_id", axis=1)

model = IsolationForest(contamination=0.2)
model.fit(X)

pickle.dump(model, open("model/model.pkl", "wb"))

print("Model trained successfully!")