from fastapi import FastAPI
import os

from appwrite_client import databases
from appwrite.id import ID

from ai.pipeline import analyze_transaction

app = FastAPI()


# =========================
# Root test
# =========================
@app.get("/")
def root():
    return {"status": "AI service running"}


# =========================
# Analyze transaction
# =========================
@app.get("/analyze/{transaction_id}")
def analyze(transaction_id: str):

    # 1️⃣ Get transaction from Appwrite
    tx = databases.get_document(
        database_id=os.getenv("APPWRITE_DATABASE_ID"),
        collection_id=os.getenv("APPWRITE_TRANSACTIONS_COLLECTION_ID"),
        document_id=transaction_id
    )

    # 2️⃣ Run AI analysis
    result = analyze_transaction(tx)
    # result = {
    #   "predictedCategory": "...",
    #   "isAnomaly": false,
    #   "riskScore": 0.01
    # }

    # 3️⃣ Save analysis result to Appwrite
    databases.create_document(
        database_id=os.getenv("APPWRITE_DATABASE_ID"),
        collection_id=os.getenv("APPWRITE_ANALYSIS_COLLECTION_ID"),
        document_id=ID.unique(),
        data={
            "transactionId": transaction_id,
            "sAnomaly": result["isAnomaly"],   # ⚠️ same name as Appwrite column
            "riskScore": result["riskScore"],
            "modelVersion": "v1.0"
        }
    )

    # 4️⃣ Return response to frontend
    return {
        "transactionId": transaction_id,
        **result
    }
