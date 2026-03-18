import pandas as pd
import pickle
from sklearn.metrics import accuracy_score

df=pd.read_csv("../dataset/ad_url_fraud_dataset_600.csv")

model=pickle.load(open("../models/model.pkl","rb"))

X=df[
[
"url_length",
"dot_count",
"hyphen_count",
"has_https",
"suspicious_word"
]
]

y=df["fraud"]

pred=model.predict(X)

print("Accuracy:",accuracy_score(y,pred))