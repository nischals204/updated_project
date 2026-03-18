import pandas as pd
import pickle
from sklearn.ensemble import RandomForestClassifier

df = pd.read_csv("dataset/advanced_ad_fraud_dataset_1000.csv")

X = df[[
"url_length",
"dot_count",
"hyphen_count",
"has_https",
"suspicious_word"
]]

y = df["fraud"]

model = RandomForestClassifier()
model.fit(X, y)

pickle.dump(model, open("models/model.pkl", "wb"))

print("Model trained successfully")