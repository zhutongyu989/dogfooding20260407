你是一名 Python 后端开发工程师。

请使用 **FastAPI + Pandas + Matplotlib** 完成以下任务，输出完整代码。

## 数据
某健身房 2025 年 3 月的每日签到数据如下（CSV 格式）：

date,checkins
2025-03-01,45
2025-03-02,52
2025-03-03,38
2025-03-04,61
2025-03-05,47
2025-03-06,55
2025-03-07,70

## 要求

1. 创建一个 FastAPI 应用
2. 写一个 GET 接口 `/stats`，功能如下：
   - 加载上述 CSV 数据（可以直接写在代码里或用 StringIO）
   - 计算 3 月份的总签到人数和日均签到人数
   - 使用 Matplotlib 生成一张折线图（x=日期，y=签到人数），保存为 `chart.png`
3. 接口返回 JSON 格式：
   ```json
   {
     "total_checkins": 368,
     "avg_daily_checkins": 52.57,
     "chart_path": "chart.png"
   }