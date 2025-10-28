
from typing import Dict, Any
# Simple rule-based categorization for demo
CATEGORIES = {
    'rent': ['rent', 'landlord'],
    'coffee': ['starbucks', 'coffee'],
    'salary': ['payroll', 'salary', 'directdeposit'],
    'groceries': ['whole foods', 'trader joe', 'grocery', 'safeway'],
    'utilities': ['utility', 'electric', 'water', 'utility bill']
}

def categorize(tx: Dict[str, Any]) -> str:
    desc = (tx.get('merchant') or tx.get('raw_description') or "").lower()
    for cat, keywords in CATEGORIES.items():
        for k in keywords:
            if k in desc:
                return cat
    return 'other'
