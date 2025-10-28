
from typing import Dict, Any
from app.models import AnalysisReport
import os
import openai

def generate_advice(user_id: str, aggregated_metrics: Dict[str,Any], user_profile: Dict[str,Any]=None) -> Dict[str,Any]:
    # IMPORTANT: in production do not send raw PII. This is a simple template showing how to call OpenAI.
    api_key = os.getenv('OPENAI_API_KEY', '') or None
    if not api_key:
        # Fallback: produce simple heuristic advice without calling OpenAI
        recs = []
        sr = aggregated_metrics.get('savings_rate', 0.0)
        if sr < 0.12:
            recs.append('Increase automatic savings to 12% of income; create automated transfer each paycheck.')
        recs.append('Review top discretionary categories: ' + ', '.join([c['category'] for c in aggregated_metrics.get('top_categories',[])[:3]]))
        return {
            'user_id': user_id,
            'recommendations': recs,
            'rationale': 'Generated locally because OPENAI_API_KEY is not set.'
        }
    openai.api_key = api_key
    prompt = f"""You are a helpful personal finance advisor. User aggregate metrics (do not request or expose PII): {aggregated_metrics}
Provide: 1) 1-2 sentence summary, 2) Top 3 recommendations (actionable), 3) Short 4-week action plan with dollar amounts."""
    resp = openai.ChatCompletion.create(model='gpt-4o-mini', messages=[{'role':'user','content':prompt}], max_tokens=400)
    text = resp['choices'][0]['message']['content']
    return {
        'user_id': user_id,
        'recommendations': [text],
        'rationale': 'Generated from OpenAI'
    }
