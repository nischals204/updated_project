from datetime import datetime

def log_fraud(url):

    with open("logs/fraud_logs.txt","a") as f:
        f.write(f"{datetime.now()} - FRAUD: {url}\n")