from .preprocess import normalize_transaction
from .anomaly import predict
from .classifier import classify

def analyze_transaction(tx):
    tx_n = normalize_transaction(tx)

    anomaly = predict(tx_n)
    category = classify(tx_n)

    return {
        "transactionId": tx["$id"],
        "predictedCategory": category,
        "isAnomaly": anomaly["isAnomaly"],
        "riskScore": anomaly["riskScore"]
    }
