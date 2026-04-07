import matplotlib
matplotlib.use('Agg')

from fastapi import FastAPI
import pandas as pd
import matplotlib.pyplot as plt
from io import StringIO

app = FastAPI()

csv_data = """date,checkins
2025-03-01,45
2025-03-02,52
2025-03-03,38
2025-03-04,61
2025-03-05,47
2025-03-06,55
2025-03-07,70
"""

@app.get("/stats")
def get_stats():
    df = pd.read_csv(StringIO(csv_data))
    
    total_checkins = int(df['checkins'].sum())
    avg_daily_checkins = float(round(df['checkins'].mean(), 2))
    
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.plot(df['date'], df['checkins'], marker='o', linewidth=2, color='#2E86AB')
    ax.set_title('Gym Daily Check-ins - March 2025', fontsize=14, pad=20)
    ax.set_xlabel('Date', fontsize=12)
    ax.set_ylabel('Number of Check-ins', fontsize=12)
    ax.grid(True, alpha=0.3)
    plt.xticks(rotation=45)
    
    for i, v in enumerate(df['checkins']):
        ax.text(i, v + 1, str(v), ha='center')
    
    plt.tight_layout()
    fig.savefig('chart.png', dpi=150)
    plt.close(fig)
    
    return {
        "total_checkins": total_checkins,
        "avg_daily_checkins": avg_daily_checkins,
        "chart_path": "chart.png"
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
