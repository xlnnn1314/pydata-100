CSS = r"""
:root {
    --ink: #0b1f2a;
    --ink-soft: #19382f;
    --muted: #65766d;
    --line: #e0e9e3;
    --paper: #f5f7f4;
    --surface: #ffffff;
    --accent: #0e7c5a;
    --accent-deep: #0a5b43;
    --accent-soft: #e8f6ef;
    --amber: #e9a23b;
    --danger: #c33a2e;
}

html, body, [class*="css"] {
    font-family: "Inter", "Noto Sans SC", "PingFang SC", "Microsoft YaHei", "Segoe UI", sans-serif;
}

.stApp {
    background:
        radial-gradient(1000px 460px at 90% -8%, #dff3e8 0%, rgba(223, 243, 232, 0) 62%),
        radial-gradient(700px 400px at 0% 12%, #eef3df 0%, rgba(238, 243, 223, 0) 55%),
        var(--paper);
    color: var(--ink);
}

.block-container {
    max-width: 1180px;
    padding: 1.8rem 2.1rem 4rem;
}

header[data-testid="stHeader"] {
    background: transparent;
}

[data-testid="stToolbar"] {
    display: none;
}

#MainMenu, footer {
    visibility: hidden;
}

h1, h2, h3, h4 {
    color: var(--ink);
}

[data-testid="stSidebar"] {
    background: #fbfdfa;
    border-right: 1px solid var(--line);
}

[data-testid="stSidebar"] > div:first-child {
    padding-top: 1.45rem;
}

.side-brand {
    display: flex;
    align-items: center;
    gap: 0.7rem;
    padding: 0 0.2rem 1.15rem;
}

.side-logo {
    width: 39px;
    height: 39px;
    border-radius: 12px;
    display: grid;
    place-items: center;
    flex-shrink: 0;
    background: linear-gradient(135deg, #0e7c5a, #092d27);
    color: #d6ffea;
    font-family: Georgia, "Times New Roman", serif;
    font-size: 1.1rem;
    font-weight: 800;
    box-shadow: 0 8px 20px rgba(14, 124, 90, 0.22);
}

.side-brand strong {
    display: block;
    color: var(--ink);
    font-size: 0.94rem;
    line-height: 1.15;
    letter-spacing: -0.01em;
}

.side-brand span {
    display: block;
    margin-top: 2px;
    color: #7e8e84;
    font-size: 0.68rem;
    letter-spacing: 0.04em;
}

.side-label {
    padding: 0.25rem 0.2rem 0.45rem;
    color: #94a299;
    font-size: 0.64rem;
    font-weight: 800;
    letter-spacing: 0.16em;
    text-transform: uppercase;
}

.side-rule {
    height: 1px;
    margin: 1.1rem 0 0.9rem;
    background: var(--line);
}

[data-testid="stSidebar"] div[role="radiogroup"] {
    gap: 0.18rem;
}

[data-testid="stSidebar"] div[role="radiogroup"] label {
    width: 100%;
    margin: 0;
    padding: 0.55rem 0.65rem;
    border: 1px solid transparent;
    border-radius: 10px;
    background: transparent;
    transition: background 0.15s ease, border-color 0.15s ease;
}

[data-testid="stSidebar"] div[role="radiogroup"] label:hover {
    background: #f1f8f4;
}

[data-testid="stSidebar"] div[role="radiogroup"] label:has(input:checked) {
    background: #e8f6ef;
    border-color: #cde9dd;
}

[data-testid="stSidebar"] div[role="radiogroup"] label p {
    font-size: 0.83rem;
    color: #43594e;
    font-weight: 550;
}

[data-testid="stSidebar"] [data-testid="stRadioOption"] > div > div:first-child {
    display: none;
}

[data-testid="stSidebar"] [data-testid="stRadioOption"] > div {
    align-items: center;
}

[data-testid="stSidebar"] div[role="radiogroup"] label:has(input:checked) p {
    color: #0a5b43;
    font-weight: 700;
}

.side-progress {
    margin: 0.25rem 0.05rem 0.45rem;
    padding: 0.95rem;
    border: 1px solid var(--line);
    border-radius: 15px;
    background: #ffffff;
    box-shadow: 0 10px 28px rgba(14, 60, 43, 0.035);
}

.side-progress-head {
    display: flex;
    align-items: flex-end;
    justify-content: space-between;
    gap: 0.5rem;
}

.side-progress-head span {
    color: #798a80;
    font-size: 0.67rem;
}

.side-progress-head strong {
    color: #0a3c2e;
    font-size: 1.28rem;
    line-height: 1;
    letter-spacing: -0.035em;
}

.side-progress-head small {
    color: #8a998f;
    font-size: 0.68rem;
    font-weight: 500;
}

.side-progress-meta {
    display: flex;
    justify-content: space-between;
    gap: 0.6rem;
    margin-top: 0.55rem;
    color: #87968c;
    font-size: 0.65rem;
}

.side-track {
    height: 6px;
    margin-top: 0.65rem;
    overflow: hidden;
    border-radius: 999px;
    background: #eaf0eb;
}

.side-track > span {
    display: block;
    height: 100%;
    border-radius: 999px;
    background: linear-gradient(90deg, #0e7c5a, #45c79e);
}

.side-mini {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 0.45rem;
    margin: 0.65rem 0 0.1rem;
}

.side-mini > div {
    padding: 0.55rem 0.62rem;
    border-radius: 10px;
    background: #f6faf7;
    border: 1px solid #edf2ee;
}

.side-mini span {
    display: block;
    color: #819087;
    font-size: 0.62rem;
}

.side-mini b {
    display: block;
    margin-top: 2px;
    color: #26473a;
    font-size: 0.8rem;
    font-weight: 700;
}

.side-foot {
    margin: 1.4rem 0.2rem 1rem;
    color: #9aa79f;
    font-size: 0.63rem;
    line-height: 1.65;
}

.stButton > button {
    min-height: 2.55rem;
    padding: 0.52rem 1.05rem;
    border: 1px solid #d7e4dc;
    border-radius: 999px;
    background: #ffffff;
    color: #19382f;
    font-size: 0.8rem;
    font-weight: 650;
    box-shadow: none;
    transition: all 0.15s ease;
}

.stButton > button:hover {
    border-color: #64b79b;
    background: #f3fbf7;
    color: #0a5b43;
}

.stButton > button[kind="primary"] {
    border-color: #0e7c5a;
    background: #0e7c5a;
    color: #ffffff;
    box-shadow: 0 8px 18px rgba(14, 124, 90, 0.18);
}

.stButton > button[kind="primary"]:hover {
    border-color: #0a654a;
    background: #0a654a;
    color: #ffffff;
}

.stButton > button:disabled {
    opacity: 0.45;
}

[data-testid="stVerticalBlockBorderWrapper"] {
    background: var(--surface);
    border: 1px solid var(--line);
    border-radius: 18px;
    box-shadow: 0 12px 34px rgba(20, 60, 42, 0.035);
}

.hero {
    position: relative;
    overflow: hidden;
    margin: 0 0 1.15rem;
    padding: 2.65rem 2.8rem 2.5rem;
    border-radius: 27px;
    background:
        radial-gradient(760px 350px at 96% -18%, rgba(134, 228, 197, 0.33), transparent 60%),
        linear-gradient(132deg, #071e29 0%, #0c3934 58%, #0e4b3f 100%);
    color: #f4fbf7;
    box-shadow: 0 24px 60px rgba(7, 31, 42, 0.17);
}

.hero::before {
    content: "";
    position: absolute;
    inset: 0;
    pointer-events: none;
    background-image:
        linear-gradient(rgba(255, 255, 255, 0.045) 1px, transparent 1px),
        linear-gradient(90deg, rgba(255, 255, 255, 0.045) 1px, transparent 1px);
    background-size: 46px 46px;
    mask-image: linear-gradient(to bottom, rgba(0, 0, 0, 0.62), transparent 88%);
}

.hero::after {
    content: "";
    position: absolute;
    right: -80px;
    bottom: -140px;
    width: 360px;
    height: 360px;
    border-radius: 50%;
    border: 1px solid rgba(142, 229, 198, 0.15);
    box-shadow: 0 0 0 46px rgba(142, 229, 198, 0.035), 0 0 0 94px rgba(142, 229, 198, 0.025);
    pointer-events: none;
}

.hero-inner {
    position: relative;
    z-index: 1;
    display: grid;
    grid-template-columns: minmax(0, 1.48fr) minmax(265px, 0.88fr);
    gap: 2.5rem;
    align-items: center;
}

.hero-eyebrow {
    display: flex;
    align-items: center;
    gap: 0.55rem;
    margin-bottom: 1.25rem;
    color: #9de7cc;
    font-size: 0.68rem;
    font-weight: 800;
    letter-spacing: 0.17em;
    text-transform: uppercase;
}

.hero-eyebrow i {
    display: inline-block;
    width: 7px;
    height: 7px;
    border-radius: 50%;
    background: #9de7cc;
    box-shadow: 0 0 0 5px rgba(157, 231, 204, 0.12);
}

.hero h1 {
    margin: 0 0 1rem;
    color: #f7fcf9;
    font-family: "Noto Serif SC", "Source Han Serif SC", "Songti SC", "STSong", Georgia, serif;
    font-size: clamp(2.15rem, 3.6vw, 3.32rem);
    font-weight: 600;
    line-height: 1.19;
    letter-spacing: -0.045em;
}

.hero h1 em {
    color: #9de7cc;
    font-style: normal;
}

.hero-sub {
    max-width: 38rem;
    margin: 0 0 1.45rem;
    color: #c3dbd0;
    font-size: 0.94rem;
    line-height: 1.85;
}

.hero-tags {
    display: flex;
    flex-wrap: wrap;
    gap: 0.45rem;
}

.hero-tags span {
    padding: 0.32rem 0.69rem;
    border: 1px solid rgba(188, 236, 216, 0.18);
    border-radius: 999px;
    background: rgba(255, 255, 255, 0.055);
    color: #d8f4e9;
    font-size: 0.7rem;
}

.hero-panel {
    padding: 1.25rem;
    border: 1px solid rgba(255, 255, 255, 0.14);
    border-radius: 20px;
    background: rgba(255, 255, 255, 0.065);
    box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.08);
    backdrop-filter: blur(8px);
}

.panel-kicker {
    margin-bottom: 0.9rem;
    color: #a7ead2;
    font-size: 0.62rem;
    font-weight: 800;
    letter-spacing: 0.15em;
    text-transform: uppercase;
}

.donut-wrap {
    display: flex;
    align-items: center;
    gap: 1.05rem;
}

.donut {
    width: 138px;
    height: 138px;
    flex-shrink: 0;
    display: grid;
    place-items: center;
    border-radius: 50%;
    background: conic-gradient(
        #8be8cb 0 10%,
        #f8cf78 10% 30%,
        #f7a69a 30% 50%,
        #86bbf5 50% 80%,
        #c5e574 80% 100%
    );
}

.donut-hole {
    width: 92px;
    height: 92px;
    display: grid;
    place-items: center;
    border-radius: 50%;
    background: #0c2d30;
    text-align: center;
}

.donut-hole strong {
    display: block;
    color: #ffffff;
    font-family: Georgia, "Times New Roman", serif;
    font-size: 1.7rem;
    line-height: 1;
}

.donut-hole span {
    color: #abd2c4;
    font-size: 0.6rem;
    letter-spacing: 0.04em;
}

.legend {
    flex: 1;
    min-width: 0;
}

.legend-row {
    display: flex;
    align-items: center;
    gap: 0.42rem;
    padding: 0.19rem 0;
    color: #d5eae1;
    font-size: 0.69rem;
}

.legend-row i {
    width: 7px;
    height: 7px;
    flex-shrink: 0;
    border-radius: 50%;
}

.legend-row b {
    margin-left: auto;
    color: #ffffff;
    font-weight: 650;
}

.panel-note {
    margin-top: 0.9rem;
    padding-top: 0.8rem;
    border-top: 1px solid rgba(255, 255, 255, 0.1);
    color: #a8c7ba;
    font-size: 0.7rem;
    line-height: 1.65;
}

.metrics-row {
    display: grid;
    grid-template-columns: repeat(4, minmax(0, 1fr));
    gap: 0.75rem;
    margin: 0.9rem 0 1.55rem;
}

.metric-card {
    position: relative;
    overflow: hidden;
    padding: 0.95rem 1rem 0.9rem;
    border: 1px solid var(--line);
    border-radius: 16px;
    background: rgba(255, 255, 255, 0.82);
    box-shadow: 0 8px 28px rgba(20, 60, 42, 0.035);
}

.metric-card::before {
    content: "";
    position: absolute;
    top: 0;
    left: 0;
    right: 0;
    height: 3px;
    background: #8be8cb;
}

.metric-card:nth-child(2)::before { background: #f8cf78; }
.metric-card:nth-child(3)::before { background: #86bbf5; }
.metric-card:nth-child(4)::before { background: #c5e574; }

.metric-card > span {
    color: #7d8d83;
    font-size: 0.66rem;
    font-weight: 650;
    letter-spacing: 0.03em;
}

.metric-card strong {
    display: block;
    margin: 0.28rem 0 0.16rem;
    color: #0b3d30;
    font-family: Georgia, "Times New Roman", serif;
    font-size: 1.65rem;
    line-height: 1;
    letter-spacing: -0.035em;
}

.metric-card strong small {
    margin-left: 0.17rem;
    color: #788b80;
    font-family: "Inter", "Noto Sans SC", sans-serif;
    font-size: 0.7rem;
    font-weight: 500;
    letter-spacing: 0;
}

.metric-card p {
    margin: 0;
    color: #91a097;
    font-size: 0.66rem;
    line-height: 1.5;
}

.section-head {
    margin: 1.55rem 0 0.8rem;
}

.section-kicker {
    margin-bottom: 0.3rem;
    color: var(--accent);
    font-size: 0.64rem;
    font-weight: 800;
    letter-spacing: 0.15em;
    text-transform: uppercase;
}

.section-head h2 {
    margin: 0 0 0.28rem;
    font-family: "Noto Serif SC", "Source Han Serif SC", "Songti SC", "STSong", Georgia, serif;
    font-size: 1.56rem;
    font-weight: 600;
    line-height: 1.28;
    letter-spacing: -0.03em;
}

.section-head p {
    margin: 0;
    color: #738279;
    font-size: 0.82rem;
    line-height: 1.7;
}

.progress-lab {
    margin: 0.4rem 0 1.55rem;
    padding: 1.1rem 1.25rem 1.15rem;
    border: 1px solid var(--line);
    border-radius: 18px;
    background: rgba(255, 255, 255, 0.88);
    box-shadow: 0 10px 28px rgba(20, 60, 42, 0.028);
}

.progress-head {
    display: flex;
    align-items: flex-start;
    justify-content: space-between;
    gap: 1rem;
}

.progress-title {
    color: #1e3a2f;
    font-size: 0.86rem;
    font-weight: 700;
}

.progress-title span {
    display: block;
    margin-top: 0.18rem;
    color: #87968c;
    font-size: 0.68rem;
    font-weight: 400;
}

.progress-grid {
    display: grid;
    grid-template-columns: repeat(3, minmax(0, 1fr));
    gap: 0.55rem;
    margin-top: 0.8rem;
}

.progress-cell {
    padding: 0.62rem 0.7rem;
    border: 1px solid #ebf1ed;
    border-radius: 11px;
    background: #fbfdfb;
}

.progress-cell span {
    display: block;
    color: #7e8e84;
    font-size: 0.63rem;
}

.progress-cell strong {
    display: block;
    margin-top: 0.14rem;
    color: #1a4a39;
    font-size: 1rem;
    line-height: 1.2;
}

.progress-cell small {
    margin-left: 0.1rem;
    color: #8c9b92;
    font-size: 0.64rem;
    font-weight: 500;
}

.progress-track {
    height: 8px;
    margin-top: 0.85rem;
    overflow: hidden;
    border-radius: 999px;
    background: #eaf0eb;
}

.progress-track > span {
    display: block;
    height: 100%;
    border-radius: 999px;
    background: linear-gradient(90deg, #0e7c5a, #45c79e);
}

.path-card {
    padding: 0.12rem 0.1rem 0.25rem;
}

.path-kicker {
    margin-bottom: 0.55rem;
    color: #0e7c5a;
    font-size: 0.61rem;
    font-weight: 800;
    letter-spacing: 0.12em;
    text-transform: uppercase;
}

.path-title {
    margin-bottom: 0.28rem;
    color: #132e24;
    font-size: 1.05rem;
    font-weight: 750;
    letter-spacing: -0.02em;
}

.path-desc {
    min-height: 3.25rem;
    margin-bottom: 0.4rem;
    color: #6e7e74;
    font-size: 0.76rem;
    line-height: 1.65;
}

.path-card .stButton {
    margin-top: 0.15rem;
}

.structure-list {
    overflow: hidden;
    border: 1px solid var(--line);
    border-radius: 18px;
    background: #ffffff;
    box-shadow: 0 12px 34px rgba(20, 60, 42, 0.03);
}

.structure-row {
    display: grid;
    grid-template-columns: 42px minmax(0, 1fr) 75px 50px;
    align-items: center;
    gap: 0.65rem;
    padding: 0.92rem 1.15rem;
    border-bottom: 1px solid #eef3ef;
}

.structure-row:last-child {
    border-bottom: 0;
}

.structure-num {
    color: #9aac9f;
    font-family: Georgia, "Times New Roman", serif;
    font-size: 1.12rem;
    font-weight: 700;
}

.structure-main strong {
    display: block;
    color: #1b382d;
    font-size: 0.82rem;
}

.structure-main span {
    display: block;
    margin-top: 2px;
    color: #819087;
    font-size: 0.65rem;
    line-height: 1.45;
}

.structure-points {
    color: #0e7c5a;
    font-size: 0.76rem;
    font-weight: 700;
    text-align: right;
}

.structure-count {
    color: #8c9a91;
    font-size: 0.64rem;
    text-align: right;
}

.reminder-grid {
    display: grid;
    grid-template-columns: repeat(3, minmax(0, 1fr));
    gap: 0.7rem;
    margin: 0.8rem 0 1.2rem;
}

.reminder {
    padding: 0.85rem 0.9rem;
    border: 1px solid #d9ebe1;
    border-radius: 14px;
    background: rgba(238, 248, 242, 0.7);
}

.reminder b {
    display: block;
    margin-bottom: 0.28rem;
    color: #15533e;
    font-size: 0.76rem;
}

.reminder span {
    display: block;
    color: #6c7d72;
    font-size: 0.68rem;
    line-height: 1.65;
}

.page-head {
    display: flex;
    align-items: flex-end;
    justify-content: space-between;
    gap: 2rem;
    padding: 1.15rem 0 0.85rem;
}

.page-head-copy {
    min-width: 0;
}

.page-eyebrow {
    margin-bottom: 0.35rem;
    color: var(--accent);
    font-size: 0.63rem;
    font-weight: 800;
    letter-spacing: 0.15em;
    text-transform: uppercase;
}

.page-head h2 {
    margin: 0 0 0.35rem;
    font-family: "Noto Serif SC", "Source Han Serif SC", "Songti SC", "STSong", Georgia, serif;
    font-size: 2.05rem;
    font-weight: 600;
    line-height: 1.18;
    letter-spacing: -0.04em;
}

.page-head p {
    max-width: 42rem;
    margin: 0;
    color: #6b7c72;
    font-size: 0.82rem;
    line-height: 1.7;
}

.page-score {
    flex-shrink: 0;
    min-width: 154px;
    padding: 0.8rem 1.1rem;
    border-radius: 16px;
    background: linear-gradient(135deg, #0a2b25, #10483b);
    color: #ffffff;
    box-shadow: 0 12px 28px rgba(9, 44, 37, 0.15);
}

.page-score span {
    display: block;
    color: #9cd8c2;
    font-size: 0.61rem;
    font-weight: 700;
    letter-spacing: 0.11em;
    text-transform: uppercase;
}

.page-score strong {
    display: block;
    margin-top: 0.15rem;
    font-family: Georgia, "Times New Roman", serif;
    font-size: 1.65rem;
    line-height: 1.15;
}

.page-score small {
    margin-left: 0.15rem;
    color: #b9ddcf;
    font-family: "Inter", "Noto Sans SC", sans-serif;
    font-size: 0.72rem;
    font-weight: 500;
}

.module-progress {
    margin: 0 0 0.95rem;
}

.module-progress-meta {
    display: flex;
    justify-content: space-between;
    gap: 1rem;
    margin-bottom: 0.38rem;
    color: #7c8d83;
    font-size: 0.68rem;
}

.module-progress .progress-track {
    margin-top: 0;
}

.q-meta {
    display: flex;
    align-items: center;
    flex-wrap: wrap;
    gap: 0.5rem;
    margin-bottom: 0.65rem;
}

.q-number {
    color: #0e7c5a;
    font-family: Georgia, "Times New Roman", serif;
    font-size: 1.5rem;
    font-weight: 700;
    line-height: 1;
    letter-spacing: -0.04em;
}

.q-topic {
    color: #728279;
    font-size: 0.7rem;
}

.q-pill, .q-points {
    margin-left: 0.2rem;
    padding: 0.2rem 0.54rem;
    border-radius: 999px;
    font-size: 0.63rem;
}

.q-pill {
    background: #f2f6f3;
    color: #5e7066;
}

.q-points {
    margin-left: auto;
    background: #e8f6ef;
    color: #0b6148;
    font-weight: 700;
}

.question-text {
    margin: 0 0 0.65rem;
    color: #16352c;
    font-size: 0.94rem;
    font-weight: 500;
    line-height: 1.85;
}

.question-text code {
    padding: 0.08rem 0.3rem;
    border-radius: 5px;
    background: #f0f5f2;
    color: #0a5b43;
    font-family: "Cascadia Code", Consolas, monospace;
    font-size: 0.86em;
}

.question-hint {
    margin: 0.45rem 0 0.15rem;
    color: #8a9a90;
    font-size: 0.7rem;
    line-height: 1.6;
}

.blank {
    display: inline-block;
    width: 86px;
    height: 1.15em;
    margin: 0 0.16rem;
    vertical-align: -2px;
    border-bottom: 2px solid #0e7c5a;
    border-radius: 4px 4px 0 0;
    background: linear-gradient(to top, rgba(134, 211, 181, 0.28), rgba(134, 211, 181, 0.05));
}

[data-testid="stCode"] {
    margin: 0.2rem 0 0.4rem;
}

[data-testid="stCode"] pre {
    border: 1px solid #e3ebe6;
    border-radius: 13px;
    font-size: 0.79rem;
}

div[role="radiogroup"] {
    gap: 0.45rem;
}

[data-testid="stRadioGroup"] > div {
    width: 100%;
}

[data-testid="stElementContainer"]:has([data-testid="stRadio"]) {
    width: 100%;
}

[data-testid="stRadio"], [data-testid="stRadioGroup"] {
    width: 100%;
}

div[role="radiogroup"] label {
    width: 100%;
    margin: 0;
    padding: 0.62rem 0.82rem;
    border: 1px solid #e3ebe6;
    border-radius: 11px;
    background: #fcfdfc;
    transition: border-color 0.15s ease, background 0.15s ease;
}

div[role="radiogroup"] label:hover {
    border-color: #9bd2bb;
    background: #f5fbf8;
}

div[role="radiogroup"] label:has(input:checked) {
    border-color: #64b79b;
    background: #eaf7f1;
    box-shadow: inset 0 0 0 1px rgba(14, 124, 90, 0.14);
}

div[role="radiogroup"] label p {
    color: #29473b;
    font-size: 0.84rem;
    line-height: 1.55;
}

.stTextInput input {
    border-color: #dfe9e3;
    border-radius: 11px;
    background: #fcfdfc;
    color: #153a2e;
}

.stTextInput input:focus {
    border-color: #64b79b;
    box-shadow: 0 0 0 2px rgba(14, 124, 90, 0.1);
}

.stTextInput label {
    color: #5f7266;
    font-size: 0.74rem;
}

.stTextArea textarea {
    border-color: #dfe9e3;
    border-radius: 11px;
    background: #fcfdfc;
    color: #153a2e;
    font-size: 0.8rem;
}

.stTextArea label {
    color: #5f7266;
    font-size: 0.74rem;
}

[data-testid="stExpander"] {
    border: 1px solid var(--line);
    border-radius: 13px;
    background: #fcfdfc;
}

[data-testid="stExpander"] summary {
    color: #28483b;
    font-size: 0.8rem;
    font-weight: 600;
}

[data-testid="stAlert"] {
    border-radius: 13px;
    font-size: 0.8rem;
    line-height: 1.7;
}

.answer-map {
    margin-top: 0.95rem;
    padding: 0.85rem 0.95rem;
    border: 1px solid var(--line);
    border-radius: 15px;
    background: rgba(255, 255, 255, 0.92);
}

.answer-map-head {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 0.8rem;
    margin-bottom: 0.55rem;
}

.answer-map-title {
    color: #2b4b3d;
    font-size: 0.75rem;
    font-weight: 700;
}

.answer-legend {
    display: flex;
    flex-wrap: wrap;
    gap: 0.65rem;
    color: #89988e;
    font-size: 0.61rem;
}

.answer-legend span {
    display: inline-flex;
    align-items: center;
    gap: 0.25rem;
}

.answer-legend i {
    display: inline-block;
    width: 6px;
    height: 6px;
    border-radius: 50%;
    background: #dfe8e2;
}

.answer-legend i.correct { background: #65c99f; }
.answer-legend i.wrong { background: #e28e80; }

.answer-chips {
    display: flex;
    flex-wrap: wrap;
    gap: 0.36rem;
}

.answer-chip {
    width: 31px;
    height: 31px;
    display: grid;
    place-items: center;
    border: 1px solid #e1ebe4;
    border-radius: 9px;
    background: #fbfcfb;
    color: #7d8e84;
    font-size: 0.69rem;
    font-weight: 650;
}

.answer-chip.correct {
    border-color: #bce4d0;
    background: #e9f8f0;
    color: #0d6c4c;
}

.answer-chip.wrong {
    border-color: #f1c4bc;
    background: #fceeea;
    color: #ae2f22;
}

.answer-chip.current {
    box-shadow: 0 0 0 2px #0e7c5a;
    border-color: #0e7c5a;
}

.nav-status {
    padding-top: 0.58rem;
    color: #87968c;
    font-size: 0.7rem;
    text-align: center;
}

.completion {
    margin-top: 1rem;
    padding: 1.05rem 1.15rem;
    border: 1px solid #cfe8db;
    border-radius: 16px;
    background: linear-gradient(135deg, #effaf4, #f8fdfa);
}

.completion b {
    display: block;
    margin-bottom: 0.25rem;
    color: #0b5d45;
    font-size: 0.92rem;
}

.completion span {
    color: #61766b;
    font-size: 0.75rem;
    line-height: 1.65;
}

.template-note {
    margin: 0.25rem 0 1rem;
    padding: 0.85rem 0.95rem;
    border-left: 3px solid #e9a23b;
    border-radius: 0 13px 13px 0;
    background: #fff8ec;
    color: #65532e;
    font-size: 0.76rem;
    line-height: 1.7;
}

.subject-card .q-points {
    margin-left: 0;
}

.subject-card {
    margin-bottom: 0.85rem;
}

.subject-card .stCheckbox {
    margin-top: 0.15rem;
}

.schema-grid {
    display: grid;
    grid-template-columns: repeat(3, minmax(0, 1fr));
    gap: 0.75rem;
    margin: 0.35rem 0 0.9rem;
}

.schema-card {
    padding: 0.9rem 0.95rem;
    border: 1px solid var(--line);
    border-radius: 15px;
    background: #ffffff;
    box-shadow: 0 8px 24px rgba(20, 60, 42, 0.03);
}

.schema-index {
    color: #9bac9f;
    font-family: Georgia, "Times New Roman", serif;
    font-size: 0.95rem;
    font-weight: 700;
}

.schema-name {
    margin: 0.1rem 0 0.36rem;
    color: #0b4a39;
    font-family: "Cascadia Code", Consolas, monospace;
    font-size: 0.88rem;
    font-weight: 700;
}

.schema-fields {
    color: #697b70;
    font-size: 0.69rem;
    line-height: 1.7;
}

.flow-strip {
    display: flex;
    align-items: center;
    flex-wrap: wrap;
    gap: 0.45rem;
    margin: 0.15rem 0 1.15rem;
    padding: 0.8rem 0.9rem;
    border: 1px solid #dcebe3;
    border-radius: 14px;
    background: #f4faf7;
    color: #2a4b3d;
    font-size: 0.72rem;
}

.flow-strip b {
    padding: 0.29rem 0.55rem;
    border: 1px solid #d2e6db;
    border-radius: 8px;
    background: #ffffff;
    color: #164b39;
    font-weight: 650;
}

.flow-strip span {
    color: #94a49a;
}

.case-brief {
    position: relative;
    overflow: hidden;
    margin: 0.2rem 0 1rem;
    padding: 1.55rem 1.7rem;
    border-radius: 22px;
    background: linear-gradient(132deg, #08232c, #0d3d36 70%, #124b3f);
    color: #eaf8f1;
    box-shadow: 0 18px 44px rgba(8, 35, 44, 0.14);
}

.case-brief::after {
    content: "";
    position: absolute;
    right: -60px;
    top: -90px;
    width: 230px;
    height: 230px;
    border-radius: 50%;
    background: rgba(123, 226, 190, 0.12);
}

.case-brief .case-kicker {
    margin-bottom: 0.45rem;
    color: #98e0c5;
    font-size: 0.61rem;
    font-weight: 800;
    letter-spacing: 0.15em;
    text-transform: uppercase;
}

.case-brief h2 {
    position: relative;
    z-index: 1;
    margin: 0 0 0.55rem;
    color: #f5fcf8;
    font-family: "Noto Serif SC", "Source Han Serif SC", "Songti SC", "STSong", Georgia, serif;
    font-size: 1.5rem;
    font-weight: 600;
    letter-spacing: -0.025em;
}

.case-brief p {
    position: relative;
    z-index: 1;
    max-width: 47rem;
    margin: 0;
    color: #c4dfd4;
    font-size: 0.84rem;
    line-height: 1.8;
}

.case-brief b {
    color: #ffffff;
}

.lab-head {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 1rem;
    margin-bottom: 0.1rem;
}

.lab-title {
    color: #173a2e;
    font-size: 0.92rem;
    font-weight: 750;
}

.lab-badge {
    padding: 0.24rem 0.55rem;
    border-radius: 999px;
    background: #fff2d9;
    color: #94600a;
    font-size: 0.61rem;
    font-weight: 700;
}

.lab-note {
    margin-bottom: 0.85rem;
    color: #8b9a91;
    font-size: 0.69rem;
    line-height: 1.6;
}

.lab-result {
    margin-bottom: 0.55rem;
    padding: 0.8rem 0.85rem;
    border: 1px solid #f0d6d0;
    border-radius: 13px;
    background: #fffaf8;
}

.lab-result-head {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 0.5rem;
}

.lab-result-name {
    color: #44231e;
    font-size: 0.8rem;
    font-weight: 700;
}

.lab-result-tag {
    padding: 0.2rem 0.45rem;
    border-radius: 999px;
    background: #fae2dd;
    color: #a33224;
    font-size: 0.59rem;
    font-weight: 700;
}

.lab-result-stats {
    display: grid;
    grid-template-columns: repeat(3, minmax(0, 1fr));
    gap: 0.3rem;
    margin-top: 0.45rem;
}

.lab-result-stats span {
    display: block;
    color: #a08079;
    font-size: 0.58rem;
}

.lab-result-stats b {
    display: block;
    margin-top: 1px;
    color: #4f2c25;
    font-size: 0.73rem;
}

.lab-empty {
    padding: 0.9rem;
    border: 1px dashed #d7e5dd;
    border-radius: 13px;
    background: #f7fbf9;
    color: #667b70;
    font-size: 0.72rem;
    line-height: 1.7;
}

.mini-note {
    margin: 0.2rem 0 1rem;
    padding: 0.85rem 0.95rem;
    border: 1px solid #f1dec0;
    border-radius: 13px;
    background: #fff9ef;
    color: #67532f;
    font-size: 0.73rem;
    line-height: 1.75;
}

.mini-note b {
    color: #4f3a15;
}

.footer-note {
    margin-top: 2.2rem;
    padding-top: 1rem;
    border-top: 1px solid #e2ebe5;
    color: #97a59c;
    font-size: 0.65rem;
    line-height: 1.7;
    text-align: center;
}

@media (max-width: 980px) {
    .block-container {
        padding-left: 1.2rem;
        padding-right: 1.2rem;
    }

    .hero {
        padding: 2rem 1.55rem;
    }

    .hero-inner {
        grid-template-columns: 1fr;
        gap: 1.5rem;
    }

    .hero-panel {
        max-width: 430px;
    }

    .metrics-row {
        grid-template-columns: repeat(2, minmax(0, 1fr));
    }

    .reminder-grid {
        grid-template-columns: 1fr;
    }

    .page-head {
        align-items: flex-start;
        flex-direction: column;
        gap: 0.8rem;
    }

    .page-score {
        width: 100%;
    }
}

@media (max-width: 640px) {
    .hero h1 {
        font-size: 2rem;
    }

    .donut-wrap {
        gap: 0.75rem;
    }

    .donut {
        width: 118px;
        height: 118px;
    }

    .donut-hole {
        width: 78px;
        height: 78px;
    }

    .donut-hole strong {
        font-size: 1.45rem;
    }

    .metrics-row {
        grid-template-columns: 1fr 1fr;
        gap: 0.55rem;
    }

    .metric-card {
        padding: 0.8rem;
    }

    .structure-row {
        grid-template-columns: 34px minmax(0, 1fr) 58px;
    }

    .structure-count {
        display: none;
    }

    .progress-grid {
        grid-template-columns: 1fr;
    }

    .schema-grid {
        grid-template-columns: 1fr;
    }

    .flow-strip {
        align-items: flex-start;
    }
}
"""
