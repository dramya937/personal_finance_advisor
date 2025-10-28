
from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime

class Transaction(BaseModel):
    transaction_id: str
    account_id: str
    timestamp: datetime
    amount: float
    currency: str = "USD"
    raw_description: Optional[str] = None
    merchant: Optional[str] = None
    type: Optional[str] = "debit"

class AnalysisReport(BaseModel):
    user_id: str
    net_monthly_income: float
    fixed_costs: float
    discretionary_spend: float
    savings_rate: float
    top_categories: List[dict] = Field(default_factory=list)
    recommendations: List[str] = Field(default_factory=list)
