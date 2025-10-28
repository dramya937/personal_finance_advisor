
from app.preprocess import normalize_transaction
from app.categorize import categorize
from app.metrics import aggregate_metrics

def test_small_pipeline():
    tx = {'transaction_id':'t1','account_id':'a1','timestamp':'2025-10-01T00:00:00','amount':-50.0,'raw_description':'Starbucks 001'}
    n = normalize_transaction(tx)
    assert 'merchant' in n
    cat = categorize(n)
    assert isinstance(cat, str)
    agg = aggregate_metrics([dict(n, category=cat)])
    assert 'net_monthly_income' in agg
