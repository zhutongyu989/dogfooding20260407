import pandas as pd
import matplotlib.pyplot as plt
from io import StringIO

csv_data = """date,aqi,pm25,pm10,main_pollutant
2025-01-01,85,62,78,PM2.5
2025-01-02,42,28,45,PM10
2025-01-03,156,118,142,PM2.5
2025-02-15,68,45,72,PM10
2025-02-16,210,185,198,PM2.5
2025-03-10,35,22,38,PM10
2025-03-11,95,70,92,PM2.5
"""

df = pd.read_csv(StringIO(csv_data))
df['date'] = pd.to_datetime(df['date'])

df['month'] = df['date'].dt.to_period('M')
monthly_avg_aqi = df.groupby('month')['aqi'].mean()
print("每月AQI平均值:")
print(monthly_avg_aqi)

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6))

ax1.plot(df['date'], df['aqi'], marker='o', linewidth=2, color='blue', label='AQI')
ax1.set_title('2025年1-3月每日AQI变化', fontsize=14, pad=15)
ax1.set_xlabel('日期', fontsize=12)
ax1.set_ylabel('AQI指数', fontsize=12)
ax1.tick_params(axis='x', rotation=45)
ax1.grid(True, linestyle='--', alpha=0.7)
ax1.legend()

pollutant_counts = df['main_pollutant'].value_counts()
ax2.bar(pollutant_counts.index, pollutant_counts.values, color=['orange', 'green'])
ax2.set_title('主要污染物出现次数', fontsize=14, pad=15)
ax2.set_xlabel('污染物类型', fontsize=12)
ax2.set_ylabel('出现次数', fontsize=12)

for i, v in enumerate(pollutant_counts.values):
    ax2.text(i, v + 0.05, str(v), ha='center', fontsize=12)

plt.rcParams['font.sans-serif'] = ['SimHei', 'Arial Unicode MS']
plt.rcParams['axes.unicode_minus'] = False
plt.tight_layout()

plt.savefig('/Users/edy/Desktop/home/dogfooding20260407/air_quality_chart.png', dpi=150, bbox_inches='tight')
plt.show()
