
from typing import List, Dict, Any
from collections import defaultdict
import statistics
import datetime

def aggregate_metrics(transactions: List[Dict[str,Any]]) -> Dict[str,Any]:
    # transactions is a list of normalized dicts
    by_category = defaultdict(float)
    income = 0.0
    expenses = 0.0
    for tx in transactions:
        amt = float(tx.get('amount', 0.0))
        cat = tx.get('category', 'other')
        if amt > 0:
            income += amt
        else:
            expenses += abs(amt)
        by_category[cat] += abs(amt)
    net_monthly_income = income  # in sample dataset treat income as monthly total
    fixed_costs = by_category.get('rent', 0.0) + by_category.get('utilities', 0.0)
    discretionary = sum(v for k,v in by_category.items() if k not in ('rent','utilities','salary'))
    savings_rate = max(0.0, (net_monthly_income - fixed_costs - discretionary) / net_monthly_income) if net_monthly_income>0 else 0.0
    top_categories = sorted([{'category':k,'amount':v} for k,v in by_category.items()], key=lambda x: x['amount'], reverse=True)[:5]
    return {
        'net_monthly_income': net_monthly_income,
        'fixed_costs': fixed_costs,
        'discretionary_spend': discretionary,
        'savings_rate': round(savings_rate,4),
        'top_categories': top_categories
    }
