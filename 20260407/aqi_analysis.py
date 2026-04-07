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

monthly_avg = df.groupby(df['date'].dt.to_period('M'))['aqi'].mean()
print("每月 AQI 平均值：")
print(monthly_avg)

plt.rcParams['font.sans-serif'] = ['SimHei', 'Arial Unicode MS']
plt.rcParams['axes.unicode_minus'] = False

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))

ax1.plot(df['date'], df['aqi'], marker='o', linewidth=2, color='#1f77b4')
ax1.set_title('每日 AQI 指数变化趋势', fontsize=14, pad=15)
ax1.set_xlabel('日期', fontsize=12)
ax1.set_ylabel('AQI 指数', fontsize=12)
ax1.grid(True, alpha=0.3)
ax1.tick_params(axis='x', rotation=45)

pollutant_counts = df['main_pollutant'].value_counts()
colors = ['#ff7f0e', '#2ca02c']
bars = ax2.bar(pollutant_counts.index, pollutant_counts.values, color=colors)
ax2.set_title('各主要污染物出现次数', fontsize=14, pad=15)
ax2.set_xlabel('主要污染物', fontsize=12)
ax2.set_ylabel('出现次数', fontsize=12)
ax2.bar_label(bars, padding=3)
ax2.set_ylim(0, max(pollutant_counts.values) + 1)

plt.tight_layout()
plt.show()
