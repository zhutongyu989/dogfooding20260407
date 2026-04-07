import pandas as pd
import matplotlib.pyplot as plt

# 1. 加载数据
data = """date,aqi,pm25,pm10,main_pollutant
2025-01-01,85,62,78,PM2.5
2025-01-02,42,28,45,PM10
2025-01-03,156,118,142,PM2.5
2025-02-15,68,45,72,PM10
2025-02-16,210,185,198,PM2.5
2025-03-10,35,22,38,PM10
2025-03-11,95,70,92,PM2.5"""

from io import StringIO
df = pd.read_csv(StringIO(data))

# 将 date 列转为 datetime 类型
df['date'] = pd.to_datetime(df['date'])

# 2. 按月份分组，计算每月 AQI 的平均值
df['month'] = df['date'].dt.to_period('M')
monthly_aqi = df.groupby('month')['aqi'].mean()
print("每月 AQI 平均值：")
print(monthly_aqi)
print()

# 3. 绘制图表（包含两个子图）
fig, axes = plt.subplots(1, 2, figsize=(14, 5))

# 子图1：折线图，显示每日 AQI 变化
axes[0].plot(df['date'], df['aqi'], marker='o', linestyle='-', color='b', label='AQI')
axes[0].set_title('每日 AQI 变化趋势', fontsize=14)
axes[0].set_xlabel('日期', fontsize=12)
axes[0].set_ylabel('AQI 指数', fontsize=12)
axes[0].legend()
axes[0].grid(True, linestyle='--', alpha=0.7)
axes[0].tick_params(axis='x', rotation=45)

# 子图2：柱状图，显示各主要污染物的出现次数
pollutant_counts = df['main_pollutant'].value_counts()
axes[1].bar(pollutant_counts.index, pollutant_counts.values, color=['#FF6B6B', '#4ECDC4'])
axes[1].set_title('主要污染物出现次数', fontsize=14)
axes[1].set_xlabel('污染物类型', fontsize=12)
axes[1].set_ylabel('出现次数', fontsize=12)

# 在柱状图上添加数值标签
for i, v in enumerate(pollutant_counts.values):
    axes[1].text(i, v + 0.1, str(v), ha='center', va='bottom', fontsize=11)

plt.tight_layout()
plt.savefig('/Users/edy/Desktop/home/dogfooding20260407/20260407/air_quality_analysis.png', dpi=150, bbox_inches='tight')
plt.show()
