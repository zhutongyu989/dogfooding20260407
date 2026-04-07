from fastapi import FastAPI
from io import StringIO
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from datetime import datetime

app = FastAPI(title="健身房签到统计 API")

CSV_DATA = """date,checkins
2025-03-01,45
2025-03-02,52
2025-03-03,38
2025-03-04,61
2025-03-05,47
2025-03-06,55
2025-03-07,70"""


@app.get("/stats")
def get_stats():
    df = pd.read_csv(StringIO(CSV_DATA))
    
    df['date'] = pd.to_datetime(df['date'])
    
    total_checkins = int(df['checkins'].sum())
    avg_daily_checkins = round(df['checkins'].mean(), 2)
    
    plt.figure(figsize=(10, 6))
    plt.plot(df['date'], df['checkins'], marker='o', linewidth=2, markersize=8, color='#2E86AB')
    
    plt.title('2025年3月健身房每日签到人数', fontsize=14, fontweight='bold')
    plt.xlabel('日期', fontsize=12)
    plt.ylabel('签到人数', fontsize=12)
    
    plt.gca().xaxis.set_major_formatter(mdates.DateFormatter('%m-%d'))
    plt.gca().xaxis.set_major_locator(mdates.DayLocator(interval=1))
    plt.xticks(rotation=45)
    
    plt.grid(True, linestyle='--', alpha=0.7)
    plt.tight_layout()
    
    chart_path = "chart.png"
    plt.savefig(chart_path, dpi=100, bbox_inches='tight')
    plt.close()
    
    return {
        "total_checkins": total_checkins,
        "avg_daily_checkins": avg_daily_checkins,
        "chart_path": chart_path
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8080)
