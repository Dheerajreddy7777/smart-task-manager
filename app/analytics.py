import pandas as pd
import numpy as np
from app.models import Task

def get_analytics(user_id):
    tasks = Task.query.filter_by(user_id=user_id).all()

    if not tasks:
        return {
            'total':           0,
            'completed':       0,
            'pending':         0,
            'in_progress':     0,
            'completion_pct':  0.0,
            'priority_counts': {'high': 0, 'medium': 0, 'low': 0}
        }

    df = pd.DataFrame([t.to_dict() for t in tasks])

    total       = len(df)
    completed   = int(np.sum(df['status'] == 'completed'))
    pending     = int(np.sum(df['status'] == 'pending'))
    in_progress = int(np.sum(df['status'] == 'in_progress'))

    completion_pct = round(float(np.divide(completed, total) * 100), 2)

    p_counts = df['priority'].value_counts().to_dict()
    priority_counts = {
        'high':   p_counts.get('high', 0),
        'medium': p_counts.get('medium', 0),
        'low':    p_counts.get('low', 0)
    }

    return {
        'total':           total,
        'completed':       completed,
        'pending':         pending,
        'in_progress':     in_progress,
        'completion_pct':  completion_pct,
        'priority_counts': priority_counts
    }