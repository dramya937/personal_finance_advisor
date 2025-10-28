
import argparse, json, os
from app.db import init_db, engine, transactions
def main():
    p = argparse.ArgumentParser()
    p.add_argument('--file', required=True)
    args = p.parse_args()
    init_db()
    with open(args.file) as f:
        txs = json.load(f)
    conn = engine.connect()
    for tx in txs:
        conn.execute(transactions.insert().values(transaction_id=tx.get('transaction_id'), account_id=tx.get('account_id'), raw=json.dumps(tx)))
    conn.close()
    print('Seeded db with', len(txs), 'transactions')
if __name__ == '__main__':
    main()
