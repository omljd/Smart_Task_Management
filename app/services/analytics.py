import pandas as pd
import numpy as np

def get_task_stats(tasks):
    if not tasks:
        return {
            'total': 0,
            'completed': 0,
            'pending': 0,
            'completion_rate': 0
        }
    
    # Convert tasks to a list of dicts for Pandas
    task_data = [t.to_dict() for t in tasks]
    df = pd.DataFrame(task_data)
    
    total = len(df)
    completed = len(df[df['status'] == 'Completed'])
    pending = total - completed
    
    # Use NumPy for percentage calculation
    completion_rate = np.divide(completed, total) * 100 if total > 0 else 0
    
    return {
        'total': int(total),
        'completed': int(completed),
        'pending': int(pending),
        'completion_rate': round(float(completion_rate), 2)
    }
