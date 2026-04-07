# air-quality-analyzer

基于 Pandas + Matplotlib 的空气质量数据分析小工具，用于快速分析某城市 2025 年 1–3 月的 AQI 空气质量数据。

## 项目简介

这是一个简单易用的空气质量数据分析工具，通过 Python 数据科学栈对日常空气质量监测数据进行自动化处理和可视化展示。

## 主要功能

- ✅ CSV 格式空气质量数据自动加载与解析
- ✅ 日期格式自动转换为 datetime 类型
- ✅ 按月份分组统计并计算 AQI 平均值
- ✅ 双子图可视化报告：
  - **折线图**：展示每日 AQI 指数变化趋势
  - **柱状图**：统计主要污染物的出现频次

## 技术栈

- **Python 3.8+**
- **Pandas**：数据清洗与统计分析
- **Matplotlib**：数据可视化

## 快速开始

```bash
git clone https://github.com/zhutongyu989/dogfooding20260407
cd air-quality-analyzer

pip install pandas matplotlib
python air_quality_analysis.py
```

## 数据说明

内置样本数据包含某城市 2025 年 1-3 月的每日空气质量监测指标：
- 日期、AQI 指数、PM2.5、PM10、主要污染物类型
