from datetime import datetime

def normalize_transaction(tx):
    # amount → float
    amount = float(tx["amount"])

    # createdAt → hour
    created_at = tx["$createdAt"]
    dt = datetime.fromisoformat(created_at.replace("Z", "+00:00"))
    hour = dt.hour

    return {
        "amount": amount,
        "hour": hour,
        "channel": tx.get("channel", "unknown"),
        "category": tx.get("category", "unknown")
    }
