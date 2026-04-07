from fastapi import FastAPI
from io import StringIO
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

app = FastAPI()

csv_data = """date,checkins
2025-03-01,45
2025-03-02,52
2025-03-03,38
2025-03-04,61
2025-03-05,47
2025-03-06,55
2025-03-07,70"""

@app.get("/stats")
def get_stats():
    df = pd.read_csv(StringIO(csv_data))
    
    total_checkins = int(df["checkins"].sum())
    avg_daily_checkins = round(df["checkins"].mean(), 2)
    
    plt.figure(figsize=(10, 6))
    plt.plot(df["date"], df["checkins"], marker="o", linewidth=2, markersize=8)
    plt.xlabel("Date")
    plt.ylabel("Check-ins")
    plt.title("Daily Check-ins - March 2025")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig("chart.png")
    plt.close()
    
    return {
        "total_checkins": total_checkins,
        "avg_daily_checkins": avg_daily_checkins,
        "chart_path": "chart.png"
    }
