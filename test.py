from taipy.gui import Gui, notify
import pandas as pd
import numpy as np

# --- 1. 模拟数据准备 ---
data = pd.DataFrame({
    "日期": pd.date_range(start="2024-01-01", periods=100),
    "产品": np.random.choice(["智能手机", "笔记本电脑", "平板电脑", "耳机"], 100),
    "销售额": np.random.randint(1000, 5000, 100),
    "地区": np.random.choice(["华东", "华北", "华南", "西部"], 100)
})

# 全局变量，用于双向绑定
selected_region = "所有地区"
regions = ["所有地区"] + list(data["地区"].unique())
filtered_data = data.copy()
total_sales = f"￥{filtered_data['销售额'].sum():,}"

# --- 2. 交互逻辑 ---
def on_change_region(state):
    """当用户选择地区时，触发数据更新"""
    if state.selected_region == "所有地区":
        state.filtered_data = data
    else:
        state.filtered_data = data[data["地区"] == state.selected_region]
   
    # 更新 KPI
    state.total_sales = f"￥{state.filtered_data['销售额'].sum():,}"
    notify(state, "info", f"已切换至: {state.selected_region}")

# --- 3. 布局设计 (Markdown 语法) ---
layout = """
<|toggle|theme|> 切换主题

# 🚀 年度销售数据实时看板

<layout|columns=1 1 1|gap=20px|
<card|
### 总销售额
## <|{total_sales}|text|>
|card>

<card|
### 筛选地区
<|{selected_region}|selector|lov={regions}|on_change=on_change_region|dropdown=True|>
|card>

<card|
### 数据状态
**实时同步中** 🟢
|card>
|>

---

### 销售趋势与明细

<layout|columns=2 1|gap=20px|
<|{filtered_data}|chart|type=bar|x=日期|y=销售额|title=每日销售走势图|>

<|{filtered_data}|table|height=400px|page_size=10|>
|>
"""

if __name__ == "__main__":
    Gui(page=layout).run(title="销售看板 v1.0", port=8080)