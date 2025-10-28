
from typing import Dict, Any
from datetime import datetime
import re

def normalize_transaction(tx: Dict[str, Any]) -> Dict[str, Any]:
    # Basic normalization: unify timestamp and merchant
    tx = dict(tx)
    if isinstance(tx.get("timestamp"), str):
        try:
            tx["timestamp"] = datetime.fromisoformat(tx["timestamp"])
        except Exception:
            pass
    desc = tx.get("raw_description") or ""
    # simple merchant extraction heuristic
    m = re.sub(r'[^A-Za-z0-9 &.-]', ' ', desc).strip()
    if not tx.get("merchant"):
        tx["merchant"] = m.split("  ")[0][:50] if m else None
    return tx
