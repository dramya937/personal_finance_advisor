
from typing import List
from app.models import Transaction
from datetime import datetime
import json
from app.db import engine, transactions
from app.db import SessionLocal

def ingest_transactions(tx_list: List[dict]):
    # minimal ingestion: store raw json in sqlite table
    conn = engine.connect()
    inserted = []
    for tx in tx_list:
        conn.execute(transactions.insert().values(transaction_id=tx.get("transaction_id"),
                                                  account_id=tx.get("account_id"),
                                                  raw=json.dumps(tx)))
        inserted.append(tx.get("transaction_id"))
    conn.close()
    return inserted
