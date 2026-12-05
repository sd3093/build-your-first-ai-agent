"""Early-2000s portal styling and reusable HTML snippets for the Streamlit app.

✅ PROVIDED — you don't need to edit this file. It's the styling for app.py.
"""
from __future__ import annotations

import streamlit as st


CUSTOM_CSS = """
<style>
/* ---------- App-wide tone ---------- */
:root {
  --accent: #003399;
  --accent-2: #226622;
  --panel: #fffef5;
  --panel-strong: #e4e8ef;
  --border: #7f8fa6;
  --text: #17233b;
  --text-muted: #46546a;
}

html, body, .stApp {
  font-family: Tahoma, Verdana, Arial, sans-serif !important;
}

.stApp {
  background: repeating-linear-gradient(
    0deg, #dce3ed 0px, #dce3ed 2px, #e5eaf2 2px, #e5eaf2 4px
  );
  color: var(--text);
}

.stMainBlockContainer {
  max-width: 1120px;
}

.stApp h1, .stApp h2, .stApp h3,
.stApp input, .stApp textarea, .stApp button {
  font-family: Tahoma, Verdana, Arial, sans-serif !important;
}

.stApp [data-testid="stMarkdownContainer"] a {
  color: #003399;
  text-decoration: underline;
}
.stApp [data-testid="stMarkdownContainer"] a:visited { color: #663399; }

/* Hide default Streamlit chrome we don't need */
#MainMenu, footer { visibility: hidden; }
header[data-testid="stHeader"] { background: transparent; }

/* ---------- Hero ---------- */
.hero {
  padding: 0 22px 18px;
  border-radius: 0;
  border: 2px outset #b6c2d3;
  background: var(--panel);
  margin-bottom: 16px;
  box-shadow: 3px 3px 0 #9ba8ba;
}
.hero .portal-bar {
  margin: 0 -22px 16px;
  padding: 7px 12px;
  background: linear-gradient(90deg, #00245c, #3565a1);
  color: #ffffff;
  font-size: 12px;
  font-weight: 700;
  letter-spacing: 0.06em;
  text-transform: uppercase;
}
.hero h1 {
  font-size: clamp(26px, 3vw, 34px);
  margin: 0 0 8px;
  color: var(--text);
  font-weight: 700;
  letter-spacing: -0.5px;
  color: #00245c;
  text-shadow: 1px 1px 0 #c4d1e5;
}
.hero p {
  color: var(--text-muted);
  margin: 0;
  font-size: 15px;
  line-height: 1.55;
  max-width: 760px;
}
.hero .badges {
  margin-top: 12px;
  display: flex;
  gap: 8px;
  flex-wrap: wrap;
}
.badge {
  font-size: 12px;
  padding: 4px 10px;
  border-radius: 0;
  background: var(--panel-strong);
  color: var(--text-muted);
  border: 1px solid var(--border);
}
.badge.green { background: #e4f0d6; color: #225522; border-color: #8da875; }
.badge.warn  { background: #fff2bc; color: #684700; border-color: #b59945; }

/* ---------- Agent cards ---------- */
.agent-row { display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 12px; margin: 8px 0 4px; }
.agent {
  padding: 14px;
  border-radius: 0;
  border: 2px outset #b6c2d3;
  background: var(--panel);
}
.agent.active {
  background: #e2edff;
  border-color: var(--accent);
}
.agent.done {
  background: #edf4e3;
  border-color: #8da875;
}
.agent .role {
  margin: -14px -14px 10px;
  padding: 6px 10px;
  background: #d4deed;
  border-bottom: 1px solid var(--border);
  font-size: 11px;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  color: #00245c;
  font-weight: 700;
}
.agent .name {
  font-size: 17px;
  font-weight: 600;
  color: var(--text);
  margin: 2px 0 6px;
  display: flex;
  align-items: center;
  gap: 8px;
}
.agent .desc {
  font-size: 13px;
  color: var(--text-muted);
  line-height: 1.45;
}
.agent .status {
  margin-top: 10px;
  font-size: 12px;
  color: var(--text-muted);
  display: flex;
  align-items: center;
  gap: 6px;
}
.dot {
  width: 8px; height: 8px; border-radius: 0;
  background: #8a97a8;
  display: inline-block;
}
.agent.active .dot {
  background: var(--accent);
}
.agent.done .dot { background: var(--accent-2); }

/* ---------- Verdict pill in memo ---------- */
.verdict {
  display: inline-flex; align-items: center; gap: 8px;
  padding: 8px 14px;
  border-radius: 0;
  font-weight: 700;
  font-size: 14px;
  margin: 4px 0 12px;
  border: 1px solid;
}
.verdict.go   { background: #edf7f0; color: #24704d; border-color: #b8d8c3; }
.verdict.pivot{ background: #fff7e6; color: #835800; border-color: #e5ce98; }
.verdict.pass { background: #fdf0f0; color: #a53434; border-color: #e6baba; }

/* ---------- Forms and beveled buttons ---------- */
.stApp [data-testid="stForm"] {
  padding: 18px;
  border: 2px groove #b6c2d3;
  border-radius: 0;
  background: var(--panel);
}
.stApp [data-baseweb="input"],
.stApp [data-baseweb="textarea"],
.stApp [data-baseweb="select"] > div {
  border: 2px inset #b6c2d3 !important;
  border-radius: 0 !important;
  background: #ffffff !important;
}
.stApp input, .stApp textarea { color: var(--text) !important; }

.stButton > button, .stDownloadButton > button, .stFormSubmitButton > button {
  border-radius: 0 !important;
  border: 2px outset #b6c2d3 !important;
  background: linear-gradient(#ffffff, #d4dce8) !important;
  color: #17233b !important;
  font-weight: 700 !important;
}
.stApp button[kind="primary"] {
  background: linear-gradient(#426da8, #002f78) !important;
  color: #ffffff !important;
  border-color: #7593bc !important;
}
.stButton > button:active:not(:disabled),
.stDownloadButton > button:active:not(:disabled),
.stFormSubmitButton > button:active:not(:disabled) {
  border-style: inset !important;
}
.stApp button:disabled { opacity: 0.55; }
.stApp button:focus-visible, .stApp a:focus-visible {
  outline: 2px solid #003399 !important;
  outline-offset: 3px;
}

/* ---------- Tabs ---------- */
.stTabs [data-baseweb="tab-list"] {
  gap: 3px;
  background: transparent;
}
.stTabs [data-baseweb="tab"] {
  background: var(--panel) !important;
  border: 1px solid var(--border) !important;
  border-radius: 0 !important;
  padding: 8px 16px !important;
  color: var(--text-muted) !important;
  font-weight: 700;
}
.stTabs [aria-selected="true"] {
  background: #d4deed !important;
  border-color: var(--accent) !important;
  color: var(--accent) !important;
}

/* ---------- Sidebar polish ---------- */
section[data-testid="stSidebar"] {
  background: #e4e8ef !important;
  border-right: 2px groove #b6c2d3;
}
section[data-testid="stSidebar"] h2 {
  padding: 5px 8px;
  background: #00245c;
  color: #ffffff;
  font-size: 15px;
}

/* ---------- Status / code log ---------- */
.stCode, pre {
  border-radius: 0 !important;
  font-size: 12px !important;
}
.stApp [data-testid="stAlert"],
.stApp [data-testid="stExpander"] {
  border-radius: 0 !important;
  border: 1px solid var(--border);
}

/* ---------- Result card ---------- */
.result-card {
  padding: 18px 22px;
  border-radius: 0;
  border: 2px outset #b6c2d3;
  background: var(--panel);
  margin-bottom: 12px;
}
.result-card .title {
  font-size: 13px;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  color: var(--text-muted);
  margin-bottom: 4px;
}
.result-card .idea {
  font-size: 20px;
  font-weight: 600;
  color: var(--text);
  line-height: 1.3;
}

/* Subtle scrollbars */
::-webkit-scrollbar { width: 10px; height: 10px; }
::-webkit-scrollbar-thumb { background: #b6c2d3; border-radius: 0; }
::-webkit-scrollbar-thumb:hover { background: #8a97a8; }

@media (max-width: 700px) {
  .agent-row { grid-template-columns: 1fr; }
  .hero { padding: 0 16px 16px; }
  .hero .portal-bar { margin-left: -16px; margin-right: -16px; }
}
</style>
"""


def inject_css() -> None:
    st.markdown(CUSTOM_CSS, unsafe_allow_html=True)


def hero(gemini_ok: bool) -> None:
    key_badge = (
        '<span class="badge green">Gemini configured</span>'
        if gemini_ok
        else '<span class="badge warn">API key required</span>'
    )
    st.markdown(
        f"""
        <div class="hero">
          <div class="portal-bar">Startup Research Portal :: Three-agent edition</div>
          <h1>Startup Idea Validator</h1>
          <p>Evaluate your idea with independent market research, a critical risk
          assessment, and a clear decision memo. Identify your riskiest assumption
          and the next steps to test it.</p>
          <div class="badges">
            {key_badge}
          </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def agent_cards(active: str | None = None, done: set[str] | None = None) -> None:
    """Render the three agent cards with active/done states.

    active: one of {"optimist","skeptic","strategist"} or None
    done:   set of agents that have finished
    """
    done = done or set()

    def state(name: str) -> str:
        if name in done:
            return "done"
        if name == active:
            return "active"
        return ""

    def status_text(name: str) -> str:
        if name in done:
            return "Complete"
        if name == active:
            return "In progress"
        return "Ready"

    st.markdown(
        f"""
        <div class="agent-row">
          <div class="agent {state('optimist')}">
            <div class="role">Agent 1 · Bull Case</div>
            <div class="name">The Optimist</div>
            <div class="desc">Researches market opportunities, customer demand,
            and evidence that the business could succeed.</div>
            <div class="status"><span class="dot"></span>{status_text('optimist')}</div>
          </div>
          <div class="agent {state('skeptic')}">
            <div class="role">Agent 2 · Bear Case</div>
            <div class="name">The Skeptic</div>
            <div class="desc">Examines competition, failed predecessors,
            business economics, and barriers to adoption.</div>
            <div class="status"><span class="dot"></span>{status_text('skeptic')}</div>
          </div>
          <div class="agent {state('strategist')}">
            <div class="role">Agent 3 · Synthesis</div>
            <div class="name">The Strategist</div>
            <div class="desc">Weighs both cases and recommends a direction,
            a focused MVP, and measurable validation criteria.</div>
            <div class="status"><span class="dot"></span>{status_text('strategist')}</div>
          </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def detect_verdict(memo_md: str) -> tuple[str, str] | None:
    """Return (css_class, label) tuple if a verdict is found in the memo."""
    lower = memo_md.lower()
    # Look in the first ~800 chars to avoid false positives
    head = lower[:800]
    if "🟢" in memo_md[:800] or "pursue" in head:
        return ("go", "Pursue")
    if "🟡" in memo_md[:800] or "pivot" in head:
        return ("pivot", "Pivot")
    if "🔴" in memo_md[:800] or "pass" in head:
        return ("pass", "Pass")
    return None


def verdict_pill(memo_md: str) -> None:
    v = detect_verdict(memo_md)
    if not v:
        return
    css_class, label = v
    st.markdown(
        f'<div class="verdict {css_class}">{label}</div>',
        unsafe_allow_html=True,
    )
