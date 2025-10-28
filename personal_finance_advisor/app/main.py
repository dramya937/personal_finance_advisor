
from fastapi import FastAPI, HTTPException
from typing import List
from app.models import Transaction, AnalysisReport
from app.ingest import ingest_transactions
from app.preprocess import normalize_transaction
from app.categorize import categorize
from app.metrics import aggregate_metrics
from app.advice_generator import generate_advice
from app.explainability import build_explanation
import json
from app.db import engine, transactions, init_db

app = FastAPI(title='Personal Finance Advisor - Demo')

init_db()

@app.post('/ingest')
async def ingest(tx_list: List[dict]):
    inserted = ingest_transactions(tx_list)
    return {'inserted': inserted}

@app.post('/analyze/{user_id}')
async def analyze(user_id: str, tx_list: List[dict]):
    # lightweight pipeline: normalize, categorize, aggregate, explain, generate advice
    normalized = []
    for tx in tx_list:
        n = normalize_transaction(tx)
        n['category'] = categorize(n)
        normalized.append(n)
    agg = aggregate_metrics(normalized)
    explanations = build_explanation(agg)
    advice = generate_advice(user_id, agg, user_profile={})
    return {'aggregated': agg, 'explanations': explanations, 'advice': advice}

@app.get('/advice/{user_id}')
async def advice(user_id: str):
    # In this demo we return a canned example. In a real app fetch latest metrics and user profile
    sample = {
        'user_id': user_id,
        'summary': 'You have a savings rate of ~10% and discretionary spend concentrated in coffee/food.',
        'recommendations': [
            'Auto-save 10% of each paycheck to High-Yield Savings.',
            'Set a $25/week coffee budget.',
            'Review and cancel unused subscriptions.'
        ]
    }
    return sample
