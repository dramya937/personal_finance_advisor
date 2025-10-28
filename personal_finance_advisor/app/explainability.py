
# Simple explainability storage: in production, store triggers and supporting metrics.
def build_explanation(aggregated_metrics):
    explanations = []
    if aggregated_metrics.get('savings_rate',0) < 0.12:
        explanations.append({'trigger': 'low_savings_rate', 'reason': 'Savings rate below 12% threshold'})
    if aggregated_metrics.get('fixed_costs',0) > aggregated_metrics.get('net_monthly_income',1) * 0.6:
        explanations.append({'trigger': 'high_fixed_costs', 'reason': 'Fixed costs > 60% of income'})
    return explanations
