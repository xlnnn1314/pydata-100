from __future__ import annotations

import html
import re

import altair as alt
import pandas as pd
import streamlit as st

from content import (
    DEMO_COURSES,
    DESIGN_QUESTION,
    FILLS,
    MCQS,
    PROGRAMMING_QUESTIONS,
    SHORT_QUESTIONS,
)
from styles import CSS

st.set_page_config(
    page_title="PyData 100 · Python 数据分析互动测评",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown(f"<style>{CSS}</style>", unsafe_allow_html=True)

PAGES = ["学习总览", "单项选择题", "填空题", "主观题精讲", "案例工坊"]
PAGE_LABELS = {
    "学习总览": "01  学习总览",
    "单项选择题": "02  单项选择题",
    "填空题": "03  填空题",
    "主观题精讲": "04  主观题精讲",
    "案例工坊": "05  案例工坊",
}
MASTERY_KEYS = (
    [f"master_short_{i}" for i in range(1, len(SHORT_QUESTIONS) + 1)]
    + [f"master_prog_{i}" for i in range(1, len(PROGRAMMING_QUESTIONS) + 1)]
    + ["master_design"]
)
TOTAL_QUESTIONS = (
    len(MCQS)
    + len(FILLS)
    + len(SHORT_QUESTIONS)
    + len(PROGRAMMING_QUESTIONS)
    + 1
)


# ---------------------------------------------------------------------------
# State and small helpers
# ---------------------------------------------------------------------------


def init_state() -> None:
    defaults = {
        "nav": "学习总览",
        "mcq_idx": 0,
        "fill_idx": 0,
        "mcq_answers": {},
        "fill_answers": {},
        "attempt": 0,
    }
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


def go_page(page: str) -> None:
    st.session_state.nav = page


def reset_all_progress() -> None:
    st.session_state.mcq_answers = {}
    st.session_state.fill_answers = {}
    st.session_state.mcq_idx = 0
    st.session_state.fill_idx = 0
    st.session_state.attempt += 1
    st.session_state.nav = "学习总览"
    for key in MASTERY_KEYS:
        st.session_state.pop(key, None)


def normalize_fill(value: str) -> str:
    value = value.strip().lower()
    value = re.sub(r"\s+", "", value)
    return value.replace("（", "(").replace("）", ")")


def check_fill(question: dict, raw: str) -> bool:
    value = normalize_fill(raw)
    if not value:
        return False
    validator = question["validator"]
    if validator == "exact":
        return value in {normalize_fill(item) for item in question["accept"]}
    if validator == "any":
        return any(normalize_fill(item) in value for item in question["accept"])
    if validator == "groups":
        return all(
            any(normalize_fill(word) in value for word in group)
            for group in question["groups"]
        )
    return False


def mcq_stats() -> tuple[int, int]:
    answers = st.session_state.mcq_answers
    correct = sum(1 for q in MCQS if answers.get(q["id"]) == q["answer"])
    return len(answers), correct


def fill_stats() -> tuple[int, int]:
    answers = st.session_state.fill_answers
    correct = sum(1 for item in answers.values() if item.get("correct"))
    return len(answers), correct


def mastery_stats() -> tuple[int, int]:
    mastered = sum(1 for key in MASTERY_KEYS if st.session_state.get(key))
    return mastered, len(MASTERY_KEYS)


def objective_score() -> int:
    _, mcq_correct = mcq_stats()
    _, fill_correct = fill_stats()
    return mcq_correct + fill_correct * 2


def rich_text_html(text: str) -> str:
    """Escape HTML but turn `inline code` into <code> elements."""
    pieces = re.split(r"(`[^`]+`)", text)
    out: list[str] = []
    for piece in pieces:
        if len(piece) >= 2 and piece.startswith("`") and piece.endswith("`"):
            out.append(f"<code>{html.escape(piece[1:-1])}</code>")
        else:
            out.append(html.escape(piece).replace("\n", "<br>"))
    return "".join(out)


# ---------------------------------------------------------------------------
# Shared layout pieces
# ---------------------------------------------------------------------------


def render_sidebar() -> str:
    mcq_answered, mcq_correct = mcq_stats()
    fill_answered, fill_correct = fill_stats()
    mastered, mastered_total = mastery_stats()
    answered = mcq_answered + fill_answered
    objective = objective_score()
    progress = answered / (len(MCQS) + len(FILLS)) * 100

    with st.sidebar:
        st.markdown(
            """
            <div class="side-brand">
                <div class="side-logo">P.</div>
                <div>
                    <strong>PyData 100</strong>
                    <span>Python 数据分析 · 互动测评</span>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.markdown('<div class="side-label">练习导航</div>', unsafe_allow_html=True)
        page = st.radio(
            "练习导航",
            PAGES,
            key="nav",
            format_func=lambda name: PAGE_LABELS[name],
            label_visibility="collapsed",
        )
        st.markdown('<div class="side-rule"></div>', unsafe_allow_html=True)
        st.markdown('<div class="side-label">本次会话</div>', unsafe_allow_html=True)
        st.markdown(
            f"""
            <div class="side-progress">
                <div class="side-progress-head">
                    <span>客观题得分</span>
                    <strong>{objective}<small> / 30</small></strong>
                </div>
                <div class="side-progress-meta">
                    <span>{answered} / {len(MCQS) + len(FILLS)} 已作答</span>
                    <span>自评掌握 {mastered} / {mastered_total}</span>
                </div>
                <div class="side-track"><span style="width: {progress:.1f}%"></span></div>
                <div class="side-mini">
                    <div><span>单选正确</span><b>{mcq_correct} / {len(MCQS)}</b></div>
                    <div><span>填空正确</span><b>{fill_correct} / {len(FILLS)}</b></div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.button(
            "重置全部进度",
            key="reset_all_progress",
            on_click=reset_all_progress,
            use_container_width=True,
        )
        st.markdown(
            """
            <div class="side-foot">
                单题提交后不可修改，方便回看错因。<br>
                进度保存在本次浏览器会话中。
            </div>
            """,
            unsafe_allow_html=True,
        )
    return page


def render_page_head(
    kicker: str,
    title: str,
    description: str,
    *,
    score: int | str | None = None,
    total: int | str | None = None,
    score_label: str = "当前得分",
) -> None:
    score_box = ""
    if score is not None:
        suffix = f"<small> / {total}</small>" if total is not None else ""
        score_box = f"""
        <div class="page-score">
            <span>{html.escape(score_label)}</span>
            <strong>{score}{suffix}</strong>
        </div>
        """
    st.markdown(
        f"""
        <div class="page-head">
            <div class="page-head-copy">
                <div class="page-eyebrow">{html.escape(kicker)}</div>
                <h2>{html.escape(title)}</h2>
                <p>{html.escape(description)}</p>
            </div>
            {score_box}
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_section_head(kicker: str, title: str, description: str) -> None:
    st.markdown(
        f"""
        <div class="section-head">
            <div class="section-kicker">{html.escape(kicker)}</div>
            <h2>{html.escape(title)}</h2>
            <p>{html.escape(description)}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_hero() -> None:
    st.markdown(
        """
        <section class="hero">
            <div class="hero-inner">
                <div>
                    <div class="hero-eyebrow"><i></i> Python Data Analysis · 互动测评</div>
                    <h1>把试卷里的题，<br><em>练成自己的数据直觉。</em></h1>
                    <p class="hero-sub">
                        从 pandas 筛选、正则与网页抓取，到缺失值清洗、图表演绎和课程诊断，
                        把一套试卷拆成 5 个可练习、可复盘、可自测的模块。
                    </p>
                    <div class="hero-tags">
                        <span>pandas</span>
                        <span>数据清洗</span>
                        <span>可视化</span>
                        <span>文本分析</span>
                        <span>方案设计</span>
                    </div>
                </div>
                <div class="hero-panel">
                    <div class="panel-kicker">Exam map · 100 分</div>
                    <div class="donut-wrap">
                        <div class="donut">
                            <div class="donut-hole">
                                <div><strong>100</strong><span>总分</span></div>
                            </div>
                        </div>
                        <div class="legend">
                            <div class="legend-row"><i style="background:#8be8cb"></i>单项选择 <b>10</b></div>
                            <div class="legend-row"><i style="background:#f8cf78"></i>填空题 <b>20</b></div>
                            <div class="legend-row"><i style="background:#f7a69a"></i>简答题 <b>20</b></div>
                            <div class="legend-row"><i style="background:#86bbf5"></i>编程题 <b>30</b></div>
                            <div class="legend-row"><i style="background:#c5e574"></i>设计题 <b>20</b></div>
                        </div>
                    </div>
                    <div class="panel-note">
                        单选与填空即时判分；主观题拆出得分要点，适合先写关键词、再对照复盘。
                    </div>
                </div>
            </div>
        </section>
        """,
        unsafe_allow_html=True,
    )


def render_metrics() -> None:
    st.markdown(
        f"""
        <div class="metrics-row">
            <div class="metric-card">
                <span>题目总数</span>
                <strong>{TOTAL_QUESTIONS}<small>道</small></strong>
                <p>覆盖 5 大题型</p>
            </div>
            <div class="metric-card">
                <span>模块数量</span>
                <strong>5<small>个</small></strong>
                <p>客观 → 主观 → 综合</p>
            </div>
            <div class="metric-card">
                <span>自动判分</span>
                <strong>30<small>分</small></strong>
                <p>单选、填空即时反馈</p>
            </div>
            <div class="metric-card">
                <span>自主复盘</span>
                <strong>70<small>分</small></strong>
                <p>简答、编程、设计</p>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_home() -> None:
    render_hero()
    render_metrics()

    mcq_answered, mcq_correct = mcq_stats()
    fill_answered, fill_correct = fill_stats()
    mastered, mastered_total = mastery_stats()
    answered = mcq_answered + fill_answered
    objective = objective_score()
    progress = answered / (len(MCQS) + len(FILLS)) * 100

    st.markdown(
        f"""
        <div class="progress-lab">
            <div class="progress-head">
                <div class="progress-title">
                    你的本次练习
                    <span>进度实时更新；刷新页面会重新开始。</span>
                </div>
            </div>
            <div class="progress-grid">
                <div class="progress-cell">
                    <span>客观题得分</span>
                    <strong>{objective}<small> / 30</small></strong>
                </div>
                <div class="progress-cell">
                    <span>客观题已作答</span>
                    <strong>{answered}<small> / {len(MCQS) + len(FILLS)}</small></strong>
                </div>
                <div class="progress-cell">
                    <span>主观题自评掌握</span>
                    <strong>{mastered}<small> / {mastered_total}</small></strong>
                </div>
            </div>
            <div class="progress-track"><span style="width: {progress:.1f}%"></span></div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    render_section_head(
        "Choose a track",
        "从哪一段开始？",
        "建议先把客观题做一遍，再看主观题要点，最后用案例工坊检查自己是否真的会分析。",
    )
    paths = st.columns(3, gap="medium")
    with paths[0]:
        with st.container(border=True):
            st.markdown(
                """
                <div class="path-card">
                    <div class="path-kicker">01 · 即时反馈</div>
                    <div class="path-title">单项选择题 + 填空题</div>
                    <div class="path-desc">20 道客观题，共 30 分。提交后立即看到判断、正确答案与关键解析。</div>
                </div>
                """,
                unsafe_allow_html=True,
            )
            st.button(
                "开始客观题 →",
                key="home_go_objective",
                type="primary",
                on_click=go_page,
                args=("单项选择题",),
                use_container_width=True,
            )
    with paths[1]:
        with st.container(border=True):
            st.markdown(
                """
                <div class="path-card">
                    <div class="path-kicker">02 · 要点复盘</div>
                    <div class="path-title">简答题 + 编程题</div>
                    <div class="path-desc">7 道主观题，共 50 分。先写自己的关键词，再对照参考答案和得分点。</div>
                </div>
                """,
                unsafe_allow_html=True,
            )
            st.button(
                "进入主观题精讲 →",
                key="home_go_subjective",
                on_click=go_page,
                args=("主观题精讲",),
                use_container_width=True,
            )
    with paths[2]:
        with st.container(border=True):
            st.markdown(
                """
                <div class="path-card">
                    <div class="path-kicker">03 · 综合应用</div>
                    <div class="path-title">案例工坊</div>
                    <div class="path-desc">1 道设计题，共 20 分。用三份表和一组模拟数据，练“卖得好但不满意”的诊断。</div>
                </div>
                """,
                unsafe_allow_html=True,
            )
            st.button(
                "打开案例 →",
                key="home_go_case",
                on_click=go_page,
                args=("案例工坊",),
                use_container_width=True,
            )

    render_section_head(
        "Exam map",
        "一张图看清 100 分",
        "每个模块都对应原试卷的题型、分值和核心考点。",
    )
    st.markdown(
        """
        <div class="structure-list">
            <div class="structure-row">
                <div class="structure-num">01</div>
                <div class="structure-main">
                    <strong>单项选择题</strong>
                    <span>pandas 筛选、groupby、loc/iloc、正则、requests、BeautifulSoup、Matplotlib</span>
                </div>
                <div class="structure-points">10 分</div>
                <div class="structure-count">10 题</div>
            </div>
            <div class="structure-row">
                <div class="structure-num">02</div>
                <div class="structure-main">
                    <strong>填空题</strong>
                    <span>read_excel、缺失值、均值、排序、jieba、re.sub、savefig、SnowNLP、r.text</span>
                </div>
                <div class="structure-points">20 分</div>
                <div class="structure-count">10 空</div>
            </div>
            <div class="structure-row">
                <div class="structure-num">03</div>
                <div class="structure-main">
                    <strong>简答题</strong>
                    <span>数据清洗、图表说服力、动态页面抓取、情感分析局限</span>
                </div>
                <div class="structure-points">20 分</div>
                <div class="structure-count">4 题</div>
            </div>
            <div class="structure-row">
                <div class="structure-num">04</div>
                <div class="structure-main">
                    <strong>编程题</strong>
                    <span>阅读代码、预测输出，并能解释“为什么”</span>
                </div>
                <div class="structure-points">30 分</div>
                <div class="structure-count">3 题</div>
            </div>
            <div class="structure-row">
                <div class="structure-num">05</div>
                <div class="structure-main">
                    <strong>设计题</strong>
                    <span>三表整合、指标定义、图表选择、课程诊断与改进建议</span>
                </div>
                <div class="structure-points">20 分</div>
                <div class="structure-count">1 题</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown(
        """
        <div class="reminder-grid">
            <div class="reminder">
                <b>先看粒度，再连接</b>
                <span>订单表连接评价表前，先确认“一行是什么”；否则一条订单可能被多条评价重复计算。</span>
            </div>
            <div class="reminder">
                <b>区分“空”和“零”</b>
                <span>没有评价不等于 1 分。统计评分时同时报告样本量、评论覆盖率，结论才站得住。</span>
            </div>
            <div class="reminder">
                <b>图要先回答问题</b>
                <span>图表类型、坐标轴、单位、图例都在为结论服务；别用花哨的图替自己“带节奏”。</span>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


# ---------------------------------------------------------------------------
# Objective questions
# ---------------------------------------------------------------------------


def render_answer_map(
    questions: list[dict],
    answers: dict,
    current_idx: int,
    *,
    fill: bool = False,
) -> None:
    chips: list[str] = []
    for index, question in enumerate(questions):
        state = ""
        if question["id"] in answers:
            if fill:
                is_correct = bool(answers[question["id"]].get("correct"))
            else:
                is_correct = answers[question["id"]] == question["answer"]
            state = "correct" if is_correct else "wrong"
        current = " current" if index == current_idx else ""
        chips.append(
            f'<span class="answer-chip {state}{current}">{index + 1}</span>'
        )
    st.markdown(
        f"""
        <div class="answer-map">
            <div class="answer-map-head">
                <span class="answer-map-title">答题卡</span>
                <div class="answer-legend">
                    <span><i class="correct"></i>正确</span>
                    <span><i class="wrong"></i>错误</span>
                    <span><i></i>未答</span>
                </div>
            </div>
            <div class="answer-chips">{''.join(chips)}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_mcq_page() -> None:
    questions = MCQS
    idx = st.session_state.mcq_idx
    idx = max(0, min(idx, len(questions) - 1))
    st.session_state.mcq_idx = idx
    answers = st.session_state.mcq_answers
    answered, correct = mcq_stats()

    render_page_head(
        "SECTION 01 · 客观题",
        "单项选择题",
        "10 题 · 每题 1 分 · 提交后立即判断并显示解析。",
        score=correct,
        total=len(questions),
    )
    st.markdown(
        f"""
        <div class="module-progress">
            <div class="module-progress-meta">
                <span>已作答 {answered} / {len(questions)}</span>
                <span>正确 {correct} 题</span>
            </div>
            <div class="progress-track">
                <span style="width: {answered / len(questions) * 100:.1f}%"></span>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    q = questions[idx]
    attempt = st.session_state.attempt
    radio_key = f"mcq_radio_{attempt}_{q['id']}"

    with st.container(border=True):
        st.markdown(
            f"""
            <div class="q-meta">
                <span class="q-number">Q{q["number"]:02d}</span>
                <span class="q-topic">{html.escape(q["topic"])}</span>
                <span class="q-pill">{html.escape(q["level"])}</span>
                <span class="q-points">+{q["points"]} 分</span>
            </div>
            <div class="question-text">{rich_text_html(q["question"])}</div>
            """,
            unsafe_allow_html=True,
        )
        if q.get("code"):
            st.code(q["code"], language="python")

        option_labels = list(q["options"].keys())

        def option_text(letter: str) -> str:
            return f"{letter}．{q['options'][letter]}"

        submitted = q["id"] in answers
        if submitted:
            selected = answers[q["id"]]
            st.radio(
                "选择答案",
                option_labels,
                index=option_labels.index(selected),
                format_func=option_text,
                key=radio_key,
                label_visibility="collapsed",
                disabled=True,
            )
            if selected == q["answer"]:
                st.success(
                    f"**回答正确 · +{q['points']} 分**  \n{q['explanation']}"
                )
            else:
                st.error(
                    f"**这题选错了。正确答案：{q['answer']}．"
                    f"{q['options'][q['answer']]}**  \n{q['explanation']}"
                )
        else:
            st.radio(
                "选择答案",
                option_labels,
                index=None,
                format_func=option_text,
                key=radio_key,
                label_visibility="collapsed",
            )
            if st.button(
                "提交答案",
                key=f"mcq_submit_{attempt}_{q['id']}",
                type="primary",
            ):
                choice = st.session_state.get(radio_key)
                if not choice:
                    st.warning("请先选择一个选项，再提交。")
                else:
                    answers[q["id"]] = choice
                    st.rerun()

    prev_col, mid_col, next_col = st.columns([1, 1.4, 1])
    with prev_col:
        if st.button(
            "← 上一题",
            key="mcq_prev",
            disabled=idx == 0,
            use_container_width=True,
        ):
            st.session_state.mcq_idx = idx - 1
            st.rerun()
    with mid_col:
        st.markdown(
            f'<div class="nav-status">第 {idx + 1} / {len(questions)} 题</div>',
            unsafe_allow_html=True,
        )
    with next_col:
        if st.button(
            "下一题 →",
            key="mcq_next",
            disabled=idx == len(questions) - 1,
            use_container_width=True,
        ):
            st.session_state.mcq_idx = idx + 1
            st.rerun()

    render_answer_map(questions, answers, idx)

    if answered == len(questions):
        st.markdown(
            f"""
            <div class="completion">
                <b>本模块已完成 · 得分 {correct} / {len(questions)}</b>
                <span>错题已经在答题卡里标红，可以前后翻看解析。接着去填空题继续热身。</span>
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.button(
            "进入填空题 →",
            key="mcq_done_go_fill",
            type="primary",
            on_click=go_page,
            args=("填空题",),
        )


def render_fill_page() -> None:
    questions = FILLS
    idx = st.session_state.fill_idx
    idx = max(0, min(idx, len(questions) - 1))
    st.session_state.fill_idx = idx
    answers = st.session_state.fill_answers
    answered, correct = fill_stats()

    render_page_head(
        "SECTION 02 · 客观题",
        "填空题",
        "10 空 · 每空 2 分 · 支持常见等价写法，提交后核对答案。",
        score=correct * 2,
        total=len(questions) * 2,
    )
    st.markdown(
        f"""
        <div class="module-progress">
            <div class="module-progress-meta">
                <span>已作答 {answered} / {len(questions)}</span>
                <span>正确 {correct} 空</span>
            </div>
            <div class="progress-track">
                <span style="width: {answered / len(questions) * 100:.1f}%"></span>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    q = questions[idx]
    attempt = st.session_state.attempt
    input_key = f"fill_input_{attempt}_{q['id']}"

    with st.container(border=True):
        st.markdown(
            f"""
            <div class="q-meta">
                <span class="q-number">F{q["number"]:02d}</span>
                <span class="q-topic">{html.escape(q["topic"])}</span>
                <span class="q-pill">填空</span>
                <span class="q-points">+{q["points"]} 分</span>
            </div>
            <div class="question-text">
                {q["prompt_html"].replace("[[blank]]", '<span class="blank"></span>')}
            </div>
            """,
            unsafe_allow_html=True,
        )
        if q.get("code"):
            st.code(q["code"], language="python")
        with st.expander("需要一点提示？"):
            st.caption(q["hint"])

        submitted = q["id"] in answers
        if submitted:
            item = answers[q["id"]]
            st.text_input(
                "你的答案",
                value=item["raw"],
                key=f"fill_done_{attempt}_{q['id']}",
                disabled=True,
            )
            if item["correct"]:
                st.success(
                    f"**回答正确 · +{q['points']} 分**  \n参考答案：**{q['answer']}**"
                    f"  \n{q['explanation']}"
                )
            else:
                st.error(
                    f"**还差一点。参考答案：{q['answer']}**  \n{q['explanation']}"
                )
        else:
            st.text_input(
                "你的答案",
                key=input_key,
                placeholder="输入答案后，点击下方按钮核对",
            )
            if st.button(
                "检查答案",
                key=f"fill_submit_{attempt}_{q['id']}",
                type="primary",
            ):
                raw = st.session_state.get(input_key, "")
                if not raw.strip():
                    st.warning("先写下答案，再检查。")
                else:
                    answers[q["id"]] = {
                        "raw": raw.strip(),
                        "correct": check_fill(q, raw),
                    }
                    st.rerun()

    prev_col, mid_col, next_col = st.columns([1, 1.4, 1])
    with prev_col:
        if st.button(
            "← 上一题",
            key="fill_prev",
            disabled=idx == 0,
            use_container_width=True,
        ):
            st.session_state.fill_idx = idx - 1
            st.rerun()
    with mid_col:
        st.markdown(
            f'<div class="nav-status">第 {idx + 1} / {len(questions)} 题</div>',
            unsafe_allow_html=True,
        )
    with next_col:
        if st.button(
            "下一题 →",
            key="fill_next",
            disabled=idx == len(questions) - 1,
            use_container_width=True,
        ):
            st.session_state.fill_idx = idx + 1
            st.rerun()

    render_answer_map(questions, answers, idx, fill=True)

    if answered == len(questions):
        st.markdown(
            f"""
            <div class="completion">
                <b>客观题全部完成 · 客观题得分 {objective_score()} / 30</b>
                <span>接下来对照简答题与编程题的得分要点，检查自己的表达是否完整。</span>
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.button(
            "进入主观题精讲 →",
            key="fill_done_go_subjective",
            type="primary",
            on_click=go_page,
            args=("主观题精讲",),
        )


# ---------------------------------------------------------------------------
# Subjective questions
# ---------------------------------------------------------------------------


def render_short_card(q: dict) -> None:
    with st.container(border=True):
        st.markdown(
            f"""
            <div class="q-meta">
                <span class="q-number">S{q["number"]:02d}</span>
                <span class="q-topic">{html.escape(q["topic"])}</span>
                <span class="q-points">+{q["points"]} 分</span>
            </div>
            <div class="question-text">{rich_text_html(q["question"])}</div>
            """,
            unsafe_allow_html=True,
        )
        st.text_area(
            "我的思路（可选）",
            key=f"note_short_{q['id']}",
            height=92,
            placeholder="先写下 3～5 个关键词或得分点，再展开答案对照。",
        )
        with st.expander("查看参考答案与得分要点"):
            st.markdown(q["answer"])
        st.checkbox(
            "我能在空白纸上复述核心要点",
            key=f"master_short_{q['number']}",
        )


def render_program_card(q: dict) -> None:
    with st.container(border=True):
        st.markdown(
            f"""
            <div class="q-meta">
                <span class="q-number">C{q["number"]:02d}</span>
                <span class="q-topic">{html.escape(q["topic"])}</span>
                <span class="q-points">+{q["points"]} 分</span>
            </div>
            <div class="question-text">{html.escape(q["question"])}</div>
            """,
            unsafe_allow_html=True,
        )
        st.code(q["code"], language="python")
        st.markdown("\n\n".join(q["subquestions"]))
        with st.expander("查看运行结果、答案与理由"):
            st.markdown(q["answer"])
        st.checkbox(
            "我不仅能写出结果，还能说明每一步为什么",
            key=f"master_prog_{q['number']}",
        )


def render_subjective_page() -> None:
    short_mastered = sum(
        st.session_state.get(f"master_short_{i}", False)
        for i in range(1, len(SHORT_QUESTIONS) + 1)
    )
    prog_mastered = sum(
        st.session_state.get(f"master_prog_{i}", False)
        for i in range(1, len(PROGRAMMING_QUESTIONS) + 1)
    )
    render_page_head(
        "SECTION 03 & 04 · 主观题",
        "简答与编程精讲",
        "7 道主观题，共 50 分。主观题不自动判分：先写关键词，再对照答案，最后自评。",
        score=short_mastered + prog_mastered,
        total=len(SHORT_QUESTIONS) + len(PROGRAMMING_QUESTIONS),
        score_label="已复盘",
    )
    st.markdown(
        """
        <div class="template-note">
            <b>答题顺序建议：</b>先写“问题是什么 / 为什么 / 怎么办”，再补术语和例子。
            编程题不要只写输出，至少用一句话说明关键计算过程；简答题尽量做到“观点 + 理由 + 影响”。
        </div>
        """,
        unsafe_allow_html=True,
    )

    short_tab, program_tab = st.tabs(
        [
            f"三、简答题 · {sum(q['points'] for q in SHORT_QUESTIONS)} 分",
            f"四、编程题 · {sum(q['points'] for q in PROGRAMMING_QUESTIONS)} 分",
        ]
    )
    with short_tab:
        for question in SHORT_QUESTIONS:
            render_short_card(question)
    with program_tab:
        for question in PROGRAMMING_QUESTIONS:
            render_program_card(question)


# ---------------------------------------------------------------------------
# Case workshop
# ---------------------------------------------------------------------------


def build_lab_chart(
    courses: pd.DataFrame,
    focus: pd.DataFrame,
    rating_threshold: float,
    sales_threshold: float,
) -> alt.LayerChart:
    points = (
        alt.Chart(courses)
        .mark_circle(opacity=0.86)
        .encode(
            x=alt.X(
                "paid_orders:Q",
                title="付费订单量（销量）",
                scale=alt.Scale(zero=False),
            ),
            y=alt.Y(
                "avg_rating:Q",
                title="平均评分",
                scale=alt.Scale(domain=[3.0, 5.0]),
            ),
            size=alt.Size(
                "revenue:Q",
                legend=None,
                scale=alt.Scale(range=[140, 850]),
            ),
            color=alt.Color(
                "category:N",
                title="课程类别",
                scale=alt.Scale(scheme="tableau10"),
                legend=alt.Legend(orient="bottom", columns=3),
            ),
            tooltip=[
                alt.Tooltip("course:N", title="课程"),
                alt.Tooltip("category:N", title="类别"),
                alt.Tooltip("paid_orders:Q", title="订单量", format=","),
                alt.Tooltip("revenue:Q", title="实付金额", format=",.0f"),
                alt.Tooltip("avg_rating:Q", title="平均评分", format=".1f"),
                alt.Tooltip("low_rating_share:Q", title="低分率", format=".0%"),
                alt.Tooltip("negative_rate:Q", title="负面率", format=".0%"),
            ],
        )
    )
    vline = (
        alt.Chart(pd.DataFrame({"sales": [sales_threshold]}))
        .mark_rule(color="#94a69b", strokeDash=[5, 5], strokeWidth=1.2)
        .encode(x="sales:Q")
    )
    hline = (
        alt.Chart(pd.DataFrame({"rating": [rating_threshold]}))
        .mark_rule(color="#94a69b", strokeDash=[5, 5], strokeWidth=1.2)
        .encode(y="rating:Q")
    )
    layers: list[alt.Chart] = [points, vline, hline]
    if not focus.empty:
        layers.append(
            alt.Chart(focus)
            .mark_circle(
                size=720,
                fillOpacity=0,
                stroke="#c33a2e",
                strokeWidth=2.4,
            )
            .encode(x="paid_orders:Q", y="avg_rating:Q")
        )
        layers.append(
            alt.Chart(focus)
            .mark_text(
                dy=-18,
                fontSize=11,
                fontWeight="bold",
                color="#9f2e23",
            )
            .encode(x="paid_orders:Q", y="avg_rating:Q", text="course:N")
        )
    return (
        alt.layer(*layers)
        .properties(height=400)
        .configure_axis(
            labelFontSize=10,
            titleFontSize=11,
            titleFontWeight="normal",
            gridColor="#edf2ee",
            domainColor="#d8e4dc",
            tickColor="#d8e4dc",
            labelColor="#65776c",
            titleColor="#43594e",
        )
        .configure_legend(
            labelFontSize=10,
            titleFontSize=10,
            labelColor="#65776c",
            titleColor="#43594e",
        )
        .configure_view(strokeWidth=0)
    )


def render_case_page() -> None:
    render_page_head(
        "SECTION 05 · 设计题",
        "案例工坊",
        "用一个模拟案例，把“卖得好但不满意”拆成可操作的指标、图表和改进方案。",
    )
    st.markdown(
        f"""
        <div class="case-brief">
            <div class="case-kicker">Design challenge · 20 分</div>
            <h2>{html.escape(DESIGN_QUESTION["title"])}</h2>
            <p>{rich_text_html(DESIGN_QUESTION["question"])}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    render_section_head(
        "Data sources",
        "三份表，三种粒度",
        "orders 是订单粒度，courses 是课程维度，reviews 是评价粒度。连接前先想清楚：一张订单可能对应几条评价？",
    )
    schema_cards = []
    for item in DESIGN_QUESTION["data_sources"]:
        schema_cards.append(
            f"""
            <div class="schema-card">
                <div class="schema-index">{item['icon']}</div>
                <div class="schema-name">{html.escape(item['name'])}</div>
                <div class="schema-fields">{html.escape(item['fields'])}</div>
            </div>
            """
        )
    st.markdown(
        f'<div class="schema-grid">{"".join(card.strip() for card in schema_cards)}</div>',
        unsafe_allow_html=True,
    )
    st.markdown(
        """
        <div class="flow-strip">
            <b>orders</b><span>LEFT JOIN on course_id</span><b>courses</b>
            <span>→</span><b>orders × courses</b>
            <span>LEFT JOIN on order_id</span><b>reviews（按订单先聚合）</b>
            <span>→</span><b>订单粒度宽表</b>
        </div>
        """,
        unsafe_allow_html=True,
    )

    render_section_head(
        "Interactive lab",
        "高销量 × 低评分：把阈值拖一拖",
        "下面是教学用模拟数据，不是题目提供的真实数据。拖动两个阈值，观察“优先关注”的课程如何随口径变化。",
    )
    courses = pd.DataFrame(DEMO_COURSES)

    with st.container(border=True):
        st.markdown(
            """
            <div class="lab-head">
                <div class="lab-title">课程诊断 · 四象限气泡图</div>
                <div class="lab-badge">模拟数据</div>
            </div>
            <div class="lab-note">气泡大小 = 实付金额；红色描边表示同时满足“高销量”和“低评分”的课程。</div>
            """,
            unsafe_allow_html=True,
        )
        slider_col_1, slider_col_2 = st.columns(2)
        with slider_col_1:
            rating_threshold = st.slider(
                "低评分阈值（平均评分 ≤）",
                min_value=3.2,
                max_value=4.8,
                value=4.0,
                step=0.1,
                format="%.1f",
                key="lab_rating_threshold",
            )
        with slider_col_2:
            sales_threshold = st.slider(
                "高销量阈值（付费订单量 ≥）",
                min_value=150,
                max_value=450,
                value=300,
                step=10,
                format="%d",
                key="lab_sales_threshold",
            )

        focus = courses[
            (courses["paid_orders"] >= sales_threshold)
            & (courses["avg_rating"] <= rating_threshold)
        ].sort_values("paid_orders", ascending=False)

        chart_col, result_col = st.columns([1.7, 0.95], gap="medium")
        with chart_col:
            st.altair_chart(
                build_lab_chart(
                    courses,
                    focus,
                    rating_threshold,
                    sales_threshold,
                ),
                theme=None,
                use_container_width=True,
            )
        with result_col:
            if focus.empty:
                st.markdown(
                    """
                    <div class="lab-empty">
                        <b>当前阈值下没有课程同时命中。</b><br>
                        试着提高“低评分阈值”或降低“高销量阈值”，看看哪些课程会进入优先关注区。
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
            else:
                st.markdown(
                    f"""
                    <div class="lab-head">
                        <div class="lab-title">命中 {len(focus)} 门课程</div>
                        <div class="lab-badge">优先关注</div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
                cards = []
                for _, row in focus.iterrows():
                    cards.append(
                        f"""
                        <div class="lab-result">
                            <div class="lab-result-head">
                                <span class="lab-result-name">{html.escape(row["course"])}</span>
                                <span class="lab-result-tag">销量高 × 评分低</span>
                            </div>
                            <div class="lab-result-stats">
                                <div><span>订单量</span><b>{int(row["paid_orders"]):,}</b></div>
                                <div><span>平均评分</span><b>{row["avg_rating"]:.1f}</b></div>
                                <div><span>低分率</span><b>{row["low_rating_share"]:.0%}</b></div>
                            </div>
                        </div>
                        """
                    )
                st.markdown(
                    "".join(card.strip() for card in cards),
                    unsafe_allow_html=True,
                )

        with st.expander("查看模拟数据表"):
            display = courses.rename(
                columns={
                    "course": "课程",
                    "category": "类别",
                    "paid_orders": "付费订单量",
                    "revenue": "实付金额",
                    "avg_rating": "平均评分",
                    "low_rating_share": "低分率",
                    "negative_rate": "负面率",
                }
            )
            display["实付金额"] = display["实付金额"].map(lambda x: f"¥{x:,.0f}")
            display["平均评分"] = display["平均评分"].map(lambda x: f"{x:.1f}")
            display["低分率"] = display["低分率"].map(lambda x: f"{x:.0%}")
            display["负面率"] = display["负面率"].map(lambda x: f"{x:.0%}")
            mask = (
                (courses["paid_orders"] >= sales_threshold)
                & (courses["avg_rating"] <= rating_threshold)
            ).to_numpy()
            display.insert(0, "优先关注", ["是" if flag else "" for flag in mask])
            st.dataframe(display, hide_index=True, use_container_width=True)

    render_section_head(
        "Reference notes",
        "四个子问题，逐段对照",
        "先自己回答，再展开参考思路。重点看口径、指标定义和“怎么验证”的部分。",
    )
    for part in DESIGN_QUESTION["parts"]:
        with st.expander(f"{part['label']} · 参考思路"):
            st.markdown(
                f'<div class="question-text">{rich_text_html(part["question"])}</div>',
                unsafe_allow_html=True,
            )
            st.markdown(part["answer"])

    st.markdown(
        """
        <div class="mini-note">
            <b>常见失分点：</b>直接拿订单表连接评价表，导致一单多行、销量被放大；
            把“没评价”当差评或直接删掉订单；只看平均分、不看样本量和评论覆盖率；
            图表没有结论和口径；改进建议与证据无关。写方案时，每提出一个指标或图表，都补一句“它回答什么问题”。
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.checkbox(
        "我能在 15 分钟内讲清这套方案，并说出关键口径和验证方式",
        key="master_design",
    )


def render_footer() -> None:
    st.markdown(
        """
        <div class="footer-note">
            基于《Python 数据分析》试卷整理 · 仅用于学习与自测 · 参考答案不等于唯一答案
        </div>
        """,
        unsafe_allow_html=True,
    )


# ---------------------------------------------------------------------------
# App entry
# ---------------------------------------------------------------------------


def main() -> None:
    init_state()
    page = render_sidebar()
    if page == "学习总览":
        render_home()
    elif page == "单项选择题":
        render_mcq_page()
    elif page == "填空题":
        render_fill_page()
    elif page == "主观题精讲":
        render_subjective_page()
    elif page == "案例工坊":
        render_case_page()
    render_footer()


if __name__ == "__main__":
    main()
