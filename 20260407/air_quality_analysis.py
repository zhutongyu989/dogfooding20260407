import pandas as pd
import matplotlib.pyplot as plt
from io import StringIO

data = """date,aqi,pm25,pm10,main_pollutant
2025-01-01,85,62,78,PM2.5
2025-01-02,42,28,45,PM10
2025-01-03,156,118,142,PM2.5
2025-02-15,68,45,72,PM10
2025-02-16,210,185,198,PM2.5
2025-03-10,35,22,38,PM10
2025-03-11,95,70,92,PM2.5"""

df = pd.read_csv(StringIO(data))

df['date'] = pd.to_datetime(df['date'])

df['month'] = df['date'].dt.month
monthly_aqi = df.groupby('month')['aqi'].mean()
print("每月AQI平均值：")
print(monthly_aqi)
print()

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))

ax1.plot(df['date'], df['aqi'], marker='o', linewidth=2, markersize=8, color='#2E86AB', label='AQI')
ax1.set_xlabel('日期', fontsize=12)
ax1.set_ylabel('AQI', fontsize=12)
ax1.set_title('每日AQI变化趋势', fontsize=14, fontweight='bold')
ax1.tick_params(axis='x', rotation=45)
ax1.legend(loc='upper right')
ax1.grid(True, alpha=0.3)

pollutant_counts = df['main_pollutant'].value_counts()
colors = ['#E74C3C', '#3498DB']
ax2.bar(pollutant_counts.index, pollutant_counts.values, color=colors, edgecolor='black', linewidth=1.2)
ax2.set_xlabel('主要污染物', fontsize=12)
ax2.set_ylabel('出现次数', fontsize=12)
ax2.set_title('主要污染物出现频次统计', fontsize=14, fontweight='bold')
ax2.grid(True, alpha=0.3, axis='y')

for i, v in enumerate(pollutant_counts.values):
    ax2.text(i, v + 0.1, str(v), ha='center', va='bottom', fontsize=12, fontweight='bold')

plt.tight_layout()
plt.savefig('air_quality_analysis.png', dpi=300, bbox_inches='tight')
plt.show()

print("图表已保存为 air_quality_analysis.png")
