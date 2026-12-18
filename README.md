# PyData 100 · Python 数据分析互动测评

把一份《Python 数据分析》试卷做成一个可练习、可复盘、可自测的 Streamlit Web 应用。

> **在线体验**：<https://pydata-100.streamlit.app>

![应用预览](assets/preview.png)

## 应用内容

- **5 个模块，28 道题，满分 100 分**
  - 单项选择题 10 题 / 10 分
  - 填空题 10 空 / 20 分
  - 简答题 4 题 / 20 分
  - 编程题 3 题 / 30 分
  - 设计题 1 题 / 20 分
- **即时判分**：单选提交后立即判断；填空支持常见等价写法并给出解析。
- **答题卡**：用颜色标记正确、错误和未答题目，方便定位错题。
- **主观题精讲**：简答与编程题提供分步骤参考答案，并支持勾选自评。
- **案例工坊**：围绕“卖得好但不满意”的课程诊断，提供三表整合示意、四个子问题的参考思路，以及一个可拖动阈值的交互式四象限气泡图。
- **会话内进度**：客观题得分、答题进度和主观题自评状态在本次浏览器会话中实时更新。

## 页面结构

1. **学习总览**：考试地图、练习路径、当前进度和答题提醒。
2. **单项选择题**：逐题作答、即时解析、答题卡。
3. **填空题**：逐空作答、等价答案判断、答题卡。
4. **主观题精讲**：简答题与编程题分标签页展示，包含答题卡点与自评。
5. **案例工坊**：三张数据表的结构、订单粒度宽表整合流程、模拟数据实验和四个子问题参考答案。

## 本地运行

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS / Linux: source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

浏览器打开终端中提示的本地地址，默认是 <http://localhost:8501>。

> 兼容性提示：当前依赖组合请在 **Python 3.12** 运行（Streamlit Cloud 实例也已固定为 3.12）；`altair<6` 在 Python 3.14 下会出现导入错误。

## 项目结构

```text
.
├── app.py                  # 页面、交互和图表
├── content.py              # 题库、参考答案和模拟数据
├── styles.py               # 界面样式
├── requirements.txt        # Python 依赖
├── .streamlit/config.toml  # Streamlit 主题配置
├── .gitignore
├── assets/
│   └── preview.png
└── README.md
```

## 部署到 Streamlit Community Cloud

1. 把本仓库推送到 GitHub（公开仓库）。
2. 打开 <https://share.streamlit.io/> 并登录。
3. 点击 **Create app** / **New app**，选择仓库、分支和入口文件 `app.py`。
4. 点击 **Deploy**，等待构建完成即可获得 `https://<app-name>.streamlit.app` 地址。

## 说明

- 题目和分值来自提供的《Python 数据分析》试卷；参考答案用于学习复盘，不代表唯一表述。
- 案例工坊里的课程数据是**教学模拟数据**，只用于演示分析思路，不是原题提供的真实数据。
- 本应用不需要数据库或 Streamlit secrets。
