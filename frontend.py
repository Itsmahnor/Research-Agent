import streamlit as st
from agent import run_agent, agent

# ─────────────────────────────────────────────
# Page config
# ─────────────────────────────────────────────

st.set_page_config(
    page_title="Research Agent",
    page_icon="■",
    layout="centered",
    initial_sidebar_state="collapsed",
)

# ─────────────────────────────────────────────
# Design tokens — "declassified report" theme
# The agent uncovers things and checks its own work,
# so the UI is built like a document being processed:
# each step is a black redaction bar that lifts to
# reveal text once it's done. Red is used for exactly
# one meaning — "cleared" / "verified" — nowhere else.
#
# PAPER     #f7f5ef   page background (aged paper)
# INK       #1a1a16   primary text, borders
# MUTED     #9b9890   secondary / idle text
# RULE      #ddd9cc   hairlines
# REDACT    #15140f   the censor bar itself
# CLEARED   #b3241c   accent — used only for "cleared"/"verified" marks
# ─────────────────────────────────────────────

st.markdown("""
<style>
  @import url('https://fonts.googleapis.com/css2?family=Courier+Prime:wght@400;700&family=Special+Elite&display=swap');

  *, *::before, *::after { border-radius: 0 !important; box-shadow: none !important; }

  html, body, [class*="css"],
  .stApp, .main, .block-container {
    font-family: 'Courier Prime', monospace !important;
    color: #1a1a16 !important;
    background-color: #f7f5ef !important;
  }
  .stApp { background: #f7f5ef !important; }
  .block-container { max-width: 660px !important; padding-top: 3rem !important; }

  .stMarkdown, .stMarkdown p, .stMarkdown li,
  .stMarkdown h1, .stMarkdown h2, .stMarkdown h3, .stMarkdown strong,
  [data-testid="stMarkdownContainer"] {
    color: #1a1a16 !important;
    background: transparent !important;
  }

  /* ── Header ── */
  .request-stamp {
    display: inline-block;
    border: 2px solid #1a1a16;
    color: #1a1a16;
    padding: 4px 11px;
    font-weight: 700;
    font-size: 0.66rem;
    letter-spacing: 0.18em;
    text-transform: uppercase;
    transform: rotate(-2deg);
    margin-bottom: 1.5rem;
  }
  .headline {
    font-family: 'Special Elite', monospace;
    font-size: 1.55rem;
    line-height: 1.45;
    margin: 0 0 0.8rem;
  }
  .subline {
    font-size: 0.86rem;
    color: #6f6c61;
    line-height: 1.65;
    margin: 0 0 2.5rem;
  }
  .subline b { color: #1a1a16; font-weight: 700; }

  .field-label {
    font-size: 0.7rem;
    letter-spacing: 0.1em;
    text-transform: uppercase;
    color: #9b9890;
    margin-bottom: 0.5rem;
    display: block;
  }

  /* ── Input: typewriter line ── */
  .stTextInput > div > div > input {
    background: transparent !important;
    border: none !important;
    border-bottom: 1.5px solid #1a1a16 !important;
    border-radius: 0 !important;
    color: #1a1a16 !important;
    font-family: 'Courier Prime', monospace !important;
    font-size: 0.94rem !important;
    padding: 0.55rem 0.1rem !important;
  }
  .stTextInput > div > div > input:focus {
    border-bottom: 1.5px solid #1a1a16 !important;
    box-shadow: none !important;
    outline: none !important;
  }
  .stTextInput > div > div > input::placeholder { color: #c2bfb2 !important; font-style: italic; }
  .stTextInput > div { border-radius: 0 !important; }

  /* ── Button: stamp ── */
  .stButton > button {
    background: transparent !important;
    color: #1a1a16 !important;
    border: 2px solid #1a1a16 !important;
    border-radius: 0 !important;
    padding: 0.55rem 1.4rem !important;
    font-family: 'Courier Prime', monospace !important;
    font-size: 0.78rem !important;
    font-weight: 700 !important;
    letter-spacing: 0.14em !important;
    text-transform: uppercase !important;
    width: auto !important;
    margin-top: 1.6rem !important;
    cursor: pointer !important;
    transition: transform 0.12s ease, background 0.12s ease, color 0.12s ease !important;
  }
  .stButton > button:hover {
    background: #1a1a16 !important;
    color: #f7f5ef !important;
    transform: rotate(-2deg) !important;
  }
  .stButton > button:active { transform: rotate(-2deg) translateY(1px) !important; }

  /* ── Status — redaction log ── */
  .log-wrap { margin: 2.4rem 0 2.6rem; }
  .log-head {
    font-size: 0.7rem;
    letter-spacing: 0.1em;
    text-transform: uppercase;
    color: #9b9890;
    margin-bottom: 1rem;
  }
  .step-row {
    display: flex;
    align-items: baseline;
    gap: 14px;
    font-size: 0.88rem;
    padding: 6px 0;
  }
  .step-idx { width: 18px; flex-shrink: 0; color: #c2bfb2; }
  .step-row.cleared .step-idx { color: #b3241c; }
  .redact {
    padding: 1px 4px;
    background: #15140f;
    color: transparent;
    transition: background-color 0.5s ease, color 0.5s ease;
  }
  .step-row.active .redact {
    background: linear-gradient(100deg, #15140f 0%, #4c4a42 45%, #15140f 90%);
    background-size: 240% 100%;
    animation: scan 1.3s linear infinite;
    color: transparent;
  }
  .step-row.cleared .redact { background: transparent; color: #1a1a16; padding: 1px 0; }
  @keyframes scan { 0% { background-position: 240% 0; } 100% { background-position: -40% 0; } }
  @media (prefers-reduced-motion: reduce) {
    .step-row.active .redact { animation: none; background: #15140f; }
  }
  .cleared-mark {
    color: #b3241c;
    font-size: 0.68rem;
    font-weight: 700;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    margin-left: 8px;
  }

  /* ── Report ── */
  .report-meta-row {
    display: flex;
    align-items: center;
    justify-content: space-between;
    border-top: 1.5px solid #1a1a16;
    padding-top: 1rem;
    margin-top: 2.8rem;
  }
  .report-meta-text {
    font-size: 0.7rem;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    color: #9b9890;
  }
  .report-meta-text b { color: #1a1a16; }
  .verified-badge {
    border: 2px solid #b3241c;
    color: #b3241c;
    padding: 3px 9px;
    font-weight: 700;
    font-size: 0.64rem;
    letter-spacing: 0.16em;
    text-transform: uppercase;
    transform: rotate(-3deg);
    flex-shrink: 0;
  }
  .report-body { margin-top: 1.4rem; }
  .report-body p, .report-body li {
    color: #2b2a22 !important;
    font-size: 0.92rem !important;
    line-height: 1.8 !important;
  }
  .report-body h1, .report-body h2, .report-body h3 {
    color: #1a1a16 !important;
    font-family: 'Courier Prime', monospace !important;
    font-weight: 700 !important;
    margin-top: 1.5rem !important;
    margin-bottom: 0.4rem !important;
    border: none !important;
    background: transparent !important;
  }
  .report-body h1 { font-size: 1.05rem !important; }
  .report-body h2 { font-size: 0.96rem !important; }
  .report-body h3 { font-size: 0.9rem !important; text-transform: uppercase; letter-spacing: 0.05em; }
  .report-body strong { color: #1a1a16 !important; }
  .report-body a { color: #b3241c !important; text-decoration: underline !important; }
  .report-body hr { border: none !important; border-top: 1px solid #ddd9cc !important; margin: 1rem 0 !important; }
  .report-body, .report-body * { background-color: transparent !important; }

  /* ── Error ── */
  .error-line {
    font-size: 0.86rem;
    color: #b3241c !important;
    border-left: 2px solid #b3241c;
    padding-left: 0.7rem;
    margin-top: 1.5rem;
  }
  .error-line::before { content: 'UNCLEARED — '; font-weight: 700; }

  /* ── Expanders ── */
  [data-testid="stExpander"] {
    border: none !important;
    border-top: 1px solid #ddd9cc !important;
    background: transparent !important;
    margin-top: 1.3rem !important;
  }
  [data-testid="stExpander"] summary {
    background: transparent !important;
    color: #1a1a16 !important;
    font-size: 0.76rem !important;
    font-weight: 700 !important;
    letter-spacing: 0.06em !important;
    text-transform: uppercase !important;
    padding: 0.75rem 0 !important;
  }
  [data-testid="stExpander"] [data-testid="stExpanderDetails"] {
    background: transparent !important;
    border: none !important;
    padding: 0.4rem 0 0.9rem !important;
    color: #1a1a16 !important;
  }
  [data-testid="stExpander"] [data-testid="stExpanderDetails"] p,
  [data-testid="stExpander"] [data-testid="stExpanderDetails"] li,
  [data-testid="stExpander"] [data-testid="stExpanderDetails"] a,
  [data-testid="stExpander"] [data-testid="stExpanderDetails"] code {
    color: #2b2a22 !important;
    background: transparent !important;
    font-size: 0.85rem !important;
  }
  [data-testid="stExpander"] [data-testid="stExpanderDetails"] a { color: #b3241c !important; }
  [data-testid="stExpander"] pre, [data-testid="stExpander"] code {
    background: transparent !important;
    color: #1a1a16 !important;
    border: none !important;
    border-bottom: 1px solid #ddd9cc !important;
    padding: 0.3rem 0 !important;
  }

  hr { border: none !important; border-top: 1px solid #ddd9cc !important; margin: 1.6rem 0 !important; }
  #MainMenu, footer, header { visibility: hidden; }
</style>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
# Header
# ─────────────────────────────────────────────

st.markdown("""
<div class="request-stamp">Research Request</div>
<div class="headline">Ask something. It goes and finds out — then checks its own work.</div>
<div class="subline">Five passes — <b>plan, search, read, synthesise, review</b> —
each one redacted until it clears the last.</div>
""", unsafe_allow_html=True)

st.markdown('<span class="field-label">Topic</span>', unsafe_allow_html=True)

topic = st.text_input(
    "Topic",
    placeholder="e.g. How is AI being used in Pakistani universities?",
    label_visibility="collapsed",
    key="topic_input",
)

run = st.button("File Request", key="run_btn")

# ─────────────────────────────────────────────
# Pipeline step definitions
# ─────────────────────────────────────────────

STEPS = [
    ("plan",       "Plan",       "generating search queries"),
    ("search",     "Search",     "querying Tavily"),
    ("read",       "Read",       "extracting article text"),
    ("synthesise", "Synthesise", "drafting report"),
    ("review",     "Review",     "fact-checking and finalising"),
]

# ─────────────────────────────────────────────
# Execution
# ─────────────────────────────────────────────

if run:
    if not topic.strip():
        st.markdown(
            '<div class="error-line">No query provided — type a topic above.</div>',
            unsafe_allow_html=True,
        )
    else:
        status_placeholder = st.empty()

        def render_status(current_idx: int, done: bool = False):
            rows_html = ""
            for i, (_, short, desc) in enumerate(STEPS):
                if done or i < current_idx:
                    cls = "cleared"
                    mark = '<span class="cleared-mark">cleared</span>'
                elif i == current_idx:
                    cls = "active"
                    mark = ""
                else:
                    cls = "idle"
                    mark = ""
                rows_html += (
                    f'<div class="step-row {cls}">'
                    f'<span class="step-idx">{i+1:02d}</span>'
                    f'<span><span class="redact">{short} — {desc}</span>{mark}</span>'
                    f'</div>'
                )
            status_placeholder.markdown(f"""
<div class="log-wrap">
  <div class="log-head">Processing log</div>
  {rows_html}
</div>
""", unsafe_allow_html=True)

        render_status(0)
        result_placeholder = st.empty()

        try:
            step_map = {name: i for i, (name, _, _) in enumerate(STEPS)}

            for chunk in agent.stream({"topic": topic.strip()}):
                node_name = list(chunk.keys())[0]
                if node_name in step_map:
                    finished_idx = step_map[node_name]
                    next_idx = finished_idx + 1
                    render_status(
                        next_idx if next_idx < len(STEPS) else len(STEPS),
                        done=(next_idx >= len(STEPS)),
                    )

            render_status(0, done=True)

            final_result = run_agent(topic.strip())

            result_placeholder.markdown(f"""
<div class="report-meta-row">
  <span class="report-meta-text">Final report — <b>{topic.strip()}</b></span>
  <span class="verified-badge">Verified</span>
</div>
""", unsafe_allow_html=True)

            st.markdown('<div class="report-body">', unsafe_allow_html=True)
            st.markdown(final_result["final_report"])
            st.markdown('</div>', unsafe_allow_html=True)

            with st.expander("Sources and URLs", expanded=False):
                for item in final_result.get("search_results", []):
                    st.markdown(f"- [{item['title']}]({item['url']})")

            with st.expander("Search Queries Generated", expanded=False):
                for q in final_result.get("search_queries", []):
                    st.code(q, language=None)

        except Exception as e:
            render_status(0, done=False)
            st.markdown(
                f'<div class="error-line">{str(e)}</div>',
                unsafe_allow_html=True,
            )