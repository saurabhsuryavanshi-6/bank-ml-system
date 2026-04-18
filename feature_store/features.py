def create_features(data):
    return {
        "amount": data["amount"],
        "frequency": data["frequency"],
        "avg_txn": data["amount"] / (data["frequency"] + 1)
    }