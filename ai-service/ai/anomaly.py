import numpy as np

def predict(tx):
    X = np.array([[tx["amount"], tx["hour"]]])

    # Fake anomaly logic (pour l’instant)
    risk_score = min(tx["amount"] / 1000, 1)

    return {
        "isAnomaly": risk_score > 0.8,
        "riskScore": round(risk_score, 2)
    }
