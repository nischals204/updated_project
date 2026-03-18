import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import pickle
from ml.feature_extraction import extract_features
from simulator.ad_generator import get_ad
from utils.logger import log_fraud

model = pickle.load(open("models/model.pkl","rb"))

def run_detection():

    ad = get_ad()

    features = extract_features(ad)

    prediction = model.predict([features])[0]

    if prediction == 0:
        log_fraud(ad)

    return ad, prediction