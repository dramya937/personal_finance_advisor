
Personal Finance Advisor Using Transaction Data

Overview:
This service analyzes bank transaction data to produce personalized financial advice, budgeting tips,
and savings plans suitable for embedding in a mobile banking app.

Quickstart:
1. Install dependencies:
   pip install -r requirements.txt

2. Set env vars:
   OPENAI_API_KEY (if using OpenAI), DATABASE_URL, APP_ENV

3. Seed sample data:
   python scripts/create_sample_db.py --file samples/sample_transactions.json

4. Run locally:
   uvicorn app.main:app --reload --port 8000

Endpoints:
- POST /ingest  (accepts CSV or JSON transactions)
- POST /analyze (triggers analysis on stored transactions)
- GET  /advice/{user_id}  (returns JSON advice)
- POST /set-rule (user-facing endpoint to accept an automated rule)

Design notes:
- Transactions are normalized, categorized, and aggregated before being sent as structured context to the advice generator.
- Only aggregated metrics are sent to the external LLM service (OpenAI) unless user consents to full data usage.
- The app stores explanation metadata for each recommendation for auditability.

Files:
See /app for implementation modules:
 - ingest.py, preprocess.py, categorize.py, metrics.py, advice_generator.py, explainability.py, db.py

Testing:
Run pytest in the repo root.

Security:
Encrypt sensitive fields. Use token-based auth for endpoints. Ensure user opt-in for sending data to OpenAI.


