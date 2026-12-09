import os
import time
import joblib
import requests
import pandas as pd
import plotly.graph_objects as go
import streamlit as st

from streamlit_autorefresh import st_autorefresh


# =========================================================
# PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="Smart Fruits Guard",
    layout="wide",
    initial_sidebar_state="expanded"
)
st_autorefresh(interval=20000, key="sensor_auto_refresh")


# =========================================================
# DESIGN SYSTEM (DARK, PROFESSIONAL)
# =========================================================

st.markdown(
    """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

:root {
    --bg-0: #04070f;
    --bg-1: #0a1120;
    --card: rgba(16, 26, 46, 0.72);
    --card-solid: #0f1a2e;
    --border: rgba(99, 140, 210, 0.18);
    --border-hover: rgba(99, 160, 255, 0.45);
    --text: #eaf1fc;
    --muted: #8da2c4;
    --green: #2ee59d;
    --red: #ff5d73;
    --amber: #ffb84d;
    --blue: #4da3ff;
    --violet: #a78bfa;
}

html, body, [class*="css"], .stApp {
    font-family: 'Inter', sans-serif !important;
}

.stApp {
    background:
        radial-gradient(900px 500px at 90% -10%, rgba(77,163,255,0.14), transparent 60%),
        radial-gradient(700px 500px at -10% 10%, rgba(167,139,250,0.10), transparent 60%),
        linear-gradient(180deg, #060c1a 0%, #04070f 100%);
    color: var(--text);
}

.block-container {
    max-width: 1500px;
    padding-top: 1.5rem;
    padding-bottom: 3rem;
}

#MainMenu, footer, header[data-testid="stHeader"] {
    visibility: visible !important;
}

/* Sidebar always visible: hide collapse / expand arrows */
[data-testid="stSidebarCollapseButton"],
[data-testid="stSidebarCollapsedControl"],
[data-testid="collapsedControl"],
button[kind="header"],
button[aria-label="Close sidebar"],
button[aria-label="Open sidebar"],
button[aria-label="Collapse sidebar"],
button[aria-label="Expand sidebar"] {
    display: none !important;
}
section[data-testid="stSidebar"] {
    min-width: 320px !important;
    transform: none !important;
    visibility: visible !important;
}

h1, h2, h3, h4, h5 { color: var(--text) !important; letter-spacing: -0.02em; }
p, span, label { color: var(--text); }
.stCaption, [data-testid="stCaptionContainer"] { color: var(--muted) !important; }
hr { border-color: var(--border) !important; margin: 1.6rem 0 !important; }


/* ---------- SIDEBAR ---------- */

section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #08101f 0%, #050a15 100%);
    border-right: 1px solid var(--border);
}
section[data-testid="stSidebar"] * { color: var(--text); }

.brand {
    display: flex; align-items: center; gap: 12px;
    padding: 6px 0 4px 0;
}
.brand-logo {
    width: 44px; height: 44px; border-radius: 14px;
    background: linear-gradient(135deg, #2ee59d, #4da3ff);
    display: flex; align-items: center; justify-content: center;
    font-size: 24px;
    box-shadow: 0 8px 24px rgba(46,229,157,0.25);
}
.brand-title { font-weight: 800; font-size: 17px; line-height: 1.1; }
.brand-sub { font-size: 12px; color: var(--muted); }

.side-label {
    font-size: 11px; font-weight: 700; letter-spacing: 0.12em;
    text-transform: uppercase; color: var(--muted);
    margin: 4px 0 8px 0;
}

.chip-row { display: flex; flex-direction: column; gap: 8px; }
.chip {
    display: flex; justify-content: space-between; align-items: center;
    background: rgba(255,255,255,0.03);
    border: 1px solid var(--border);
    border-radius: 12px; padding: 10px 14px;
    font-size: 13px;
}
.chip b { font-weight: 700; }
.chip span.k { color: var(--muted); }

.model-pill {
    display: flex; align-items: center; gap: 10px;
    border-radius: 12px; padding: 10px 14px; font-size: 13px; font-weight: 600;
}
.model-ok  { background: rgba(46,229,157,0.10); border: 1px solid rgba(46,229,157,0.35); color: var(--green); }
.model-off { background: rgba(255,184,77,0.10); border: 1px solid rgba(255,184,77,0.35); color: var(--amber); }

/* ---------- API KEY INPUTS ---------- */

div[data-testid="stTextInput"] input {
    background-color: #0c1629 !important;
    border: 1px solid var(--border) !important;
    border-radius: 12px !important;
    color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
}

div[data-testid="stTextInput"] input::placeholder {
    color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
    opacity: 1 !important;
}

/* ---------- SELECTED FRUIT BOX ---------- */

section[data-testid="stSidebar"] div[data-testid="stSelectbox"] div[data-baseweb="select"] {
    background-color: #ffffff !important;
    border-radius: 12px !important;
}

/* White select box */
section[data-testid="stSidebar"] div[data-testid="stSelectbox"] div[data-baseweb="select"] > div {
    background-color: #ffffff !important;
    border: 1px solid #cbd5e1 !important;
    border-radius: 12px !important;
    min-height: 42px !important;
}

/* Selected fruit text */
section[data-testid="stSidebar"] div[data-testid="stSelectbox"] div[data-baseweb="select"] [data-testid="stMarkdownContainer"],
section[data-testid="stSidebar"] div[data-testid="stSelectbox"] div[data-baseweb="select"] span {
    color: #000000 !important;
    -webkit-text-fill-color: #000000 !important;
    opacity: 1 !important;
}

/* Arrow */
section[data-testid="stSidebar"] div[data-testid="stSelectbox"] div[data-baseweb="select"] svg {
    fill: #000000 !important;
    color: #000000 !important;
    opacity: 1 !important;
}

/* Dropdown */
div[role="listbox"] {
    background-color: #ffffff !important;
}

/* Fruit options */
div[role="option"],
div[role="option"] span {
    color: #000000 !important;
    -webkit-text-fill-color: #000000 !important;
    background-color: #ffffff !important;
}

div[role="option"]:hover,
div[role="option"]:hover span {
    color: #000000 !important;
    -webkit-text-fill-color: #000000 !important;
    background-color: #e5e7eb !important;
}




/* ---------- BUTTON ---------- */

.stButton > button {
    width: 100%;
    border-radius: 12px;
    background: linear-gradient(135deg, #1a3a6b, #11264a);
    border: 1px solid rgba(77,163,255,0.4);
    color: white !important;
    font-weight: 600;
    min-height: 44px;
    transition: all 0.2s ease;
}
.stButton > button:hover {
    border-color: var(--green);
    box-shadow: 0 0 0 3px rgba(46,229,157,0.12);
    transform: translateY(-1px);
}


/* ---------- HERO ---------- */

.hero {
    position: relative; overflow: hidden;
    border: 1px solid var(--border);
    border-radius: 24px;
    padding: 28px 32px;
    background:
        radial-gradient(500px 200px at 100% 0%, rgba(77,163,255,0.18), transparent 70%),
        linear-gradient(135deg, rgba(18,30,54,0.9), rgba(8,14,28,0.9));
    display: flex; justify-content: space-between; align-items: center;
    gap: 20px; flex-wrap: wrap;
}
.hero-left { display: flex; align-items: center; gap: 20px; }
.hero-emoji {
    width: 76px; height: 76px; border-radius: 22px;
    background: rgba(255,255,255,0.05);
    border: 1px solid var(--border);
    display: flex; align-items: center; justify-content: center;
    font-size: 42px;
}
.hero-title { font-size: 30px; font-weight: 800; line-height: 1.1; margin: 0; }
.hero-sub { color: var(--muted); font-size: 14px; margin-top: 6px; }

.status-pill {
    display: inline-flex; align-items: center; gap: 10px;
    padding: 12px 22px; border-radius: 999px;
    font-weight: 800; font-size: 15px; letter-spacing: 0.04em;
}
.pill-ok  { background: rgba(46,229,157,0.12); color: var(--green); border: 1px solid rgba(46,229,157,0.45); }
.pill-bad { background: rgba(255,93,115,0.12); color: var(--red);   border: 1px solid rgba(255,93,115,0.45); }
.dot { width: 10px; height: 10px; border-radius: 50%; display: inline-block; }
.dot-ok  { background: var(--green); box-shadow: 0 0 0 0 rgba(46,229,157,0.7); animation: pulse-g 1.8s infinite; }
.dot-bad { background: var(--red);   box-shadow: 0 0 0 0 rgba(255,93,115,0.7); animation: pulse-r 1.2s infinite; }

@keyframes pulse-g { 0% { box-shadow: 0 0 0 0 rgba(46,229,157,0.6);} 70% { box-shadow: 0 0 0 12px rgba(46,229,157,0);} 100% { box-shadow: 0 0 0 0 rgba(46,229,157,0);} }
@keyframes pulse-r { 0% { box-shadow: 0 0 0 0 rgba(255,93,115,0.6);} 70% { box-shadow: 0 0 0 12px rgba(255,93,115,0);} 100% { box-shadow: 0 0 0 0 rgba(255,93,115,0);} }

.live-tag {
    display: inline-flex; align-items: center; gap: 8px;
    font-size: 12px; font-weight: 700; color: var(--green);
    background: rgba(46,229,157,0.08); border: 1px solid rgba(46,229,157,0.3);
    padding: 5px 12px; border-radius: 999px; margin-bottom: 10px;
}


/* ---------- SECTION TITLES ---------- */

.section {
    display: flex; align-items: center; gap: 12px;
    margin: 34px 0 16px 0;
}
.section .bar {
    width: 4px; height: 24px; border-radius: 4px;
    background: linear-gradient(180deg, var(--blue), var(--violet));
}
.section h3 { margin: 0; font-size: 20px; font-weight: 700; }
.section small { color: var(--muted); font-size: 13px; margin-left: 4px; }


/* ---------- KPI CARDS ---------- */

.kpi {
    background: var(--card);
    backdrop-filter: blur(10px);
    border: 1px solid var(--border);
    border-radius: 20px;
    padding: 20px 22px;
    height: 100%;
    transition: all 0.25s ease;
    position: relative; overflow: hidden;
}
.kpi:hover { border-color: var(--border-hover); transform: translateY(-3px); box-shadow: 0 16px 40px rgba(0,0,0,0.35); }
.kpi::before {
    content: ""; position: absolute; top: 0; left: 0; right: 0; height: 3px;
    background: var(--accent, var(--blue)); opacity: 0.9;
}
.kpi-head { display: flex; justify-content: space-between; align-items: center; }
.kpi-label { color: var(--muted); font-size: 12px; font-weight: 700; letter-spacing: 0.1em; text-transform: uppercase; }
.kpi-icon {
    width: 38px; height: 38px; border-radius: 12px; font-size: 19px;
    display: flex; align-items: center; justify-content: center;
    background: rgba(255,255,255,0.05);
}
.kpi-value { font-size: 38px; font-weight: 800; margin: 12px 0 2px 0; line-height: 1; }
.kpi-unit { font-size: 16px; color: var(--muted); font-weight: 600; margin-left: 4px; }
.kpi-note { font-size: 12.5px; font-weight: 600; margin-top: 8px; }
.note-ok { color: var(--green); } .note-bad { color: var(--red); } .note-neutral { color: var(--muted); }

.track {
    position: relative; height: 8px; border-radius: 8px;
    background: rgba(255,255,255,0.07); margin: 16px 0 6px 0;
}
.track .zone {
    position: absolute; left: 33.33%; width: 33.34%; top: 0; bottom: 0;
    background: rgba(46,229,157,0.40); border-radius: 8px;
}
.track .marker {
    position: absolute; top: -4px; width: 16px; height: 16px; border-radius: 50%;
    transform: translateX(-50%);
    border: 3px solid #0a1120;
    box-shadow: 0 0 12px rgba(255,255,255,0.35);
}
.track-labels { display: flex; justify-content: space-between; font-size: 11px; color: var(--muted); }

.mini-stats { display: flex; gap: 14px; margin-top: 14px; font-size: 12px; color: var(--muted); }
.mini-stats b { color: var(--text); font-weight: 700; }


/* ---------- CONDITION CARDS ---------- */

.cond {
    border-radius: 20px; padding: 22px; height: 100%;
    border: 1px solid var(--border);
    background: var(--card);
}
.cond-ok  { border-color: rgba(46,229,157,0.40); background: linear-gradient(160deg, rgba(46,229,157,0.10), rgba(16,26,46,0.7)); }
.cond-bad { border-color: rgba(255,93,115,0.45); background: linear-gradient(160deg, rgba(255,93,115,0.12), rgba(16,26,46,0.7)); }
.cond-warn{ border-color: rgba(255,184,77,0.45); background: linear-gradient(160deg, rgba(255,184,77,0.10), rgba(16,26,46,0.7)); }
.cond-top { display: flex; justify-content: space-between; align-items: center; }
.cond-name { font-size: 13px; font-weight: 700; color: var(--muted); letter-spacing: 0.08em; text-transform: uppercase; }
.badge { font-size: 11px; font-weight: 800; padding: 4px 10px; border-radius: 999px; letter-spacing: 0.06em; }
.badge-ok { background: rgba(46,229,157,0.18); color: var(--green); }
.badge-bad { background: rgba(255,93,115,0.18); color: var(--red); }
.badge-warn { background: rgba(255,184,77,0.18); color: var(--amber); }
.cond-val { font-size: 30px; font-weight: 800; margin: 12px 0 4px 0; }
.cond-req { font-size: 13px; color: var(--muted); }


/* ---------- ALERTS ---------- */

.alert {
    display: flex; align-items: center; gap: 14px;
    border-radius: 16px; padding: 16px 20px; margin-bottom: 10px;
    font-weight: 600; font-size: 14.5px;
}
.alert-bad { background: rgba(255,93,115,0.10); border: 1px solid rgba(255,93,115,0.40); border-left: 5px solid var(--red); }
.alert-ok  { background: rgba(46,229,157,0.09); border: 1px solid rgba(46,229,157,0.35); border-left: 5px solid var(--green); }


/* ---------- REFERENCE ---------- */

.ref-card {
    background: var(--card); border: 1px solid var(--border);
    border-radius: 20px; padding: 20px 22px; height: 100%;
}
.ref-card .t { font-size: 12px; font-weight: 700; color: var(--muted); letter-spacing: 0.1em; text-transform: uppercase; }
.ref-card .v { font-size: 26px; font-weight: 800; margin-top: 8px; }
.ref-card .d { font-size: 13.5px; color: #c4d3ea; margin-top: 6px; line-height: 1.5; }


/* ---------- TABS / DATAFRAME / EXPANDER / PLOTLY ---------- */

button[data-baseweb="tab"] { color: var(--muted) !important; font-weight: 600; }
button[data-baseweb="tab"][aria-selected="true"] { color: var(--text) !important; }
div[data-baseweb="tab-highlight"] { background: var(--blue) !important; }

div[data-testid="stDataFrame"] {
    border: 1px solid var(--border); border-radius: 16px; overflow: hidden;
}
div[data-testid="stExpander"] {
    background: var(--card); border: 1px solid var(--border); border-radius: 16px;
}
div[data-testid="stPlotlyChart"] {
    background: var(--card);
    border: 1px solid var(--border);
    border-radius: 20px;
    padding: 6px;
    overflow: hidden;
}
div[data-testid="stAlert"] { border-radius: 14px; }

.footer {
    text-align: center; color: var(--muted); font-size: 12.5px;
    padding: 10px 0; line-height: 1.8;
}
</style>
""",
    unsafe_allow_html=True,
)


# =========================================================
# HELPERS
# =========================================================

def html(block: str):
    """Render HTML safely (strip indentation so markdown never turns it into a code block)."""
    cleaned = "".join(line.strip() for line in block.splitlines())
    st.markdown(cleaned, unsafe_allow_html=True)


def section(title: str, subtitle: str = ""):
    sub = f"<small>{subtitle}</small>" if subtitle else ""
    html(
        f"""
        <div class="section"><div class="bar"></div><h3>{title}</h3>{sub}</div>
        """
    )


def position_percent(value, lo, hi):
    """Position of value on a track where the optimal zone is the middle third."""
    span = hi - lo
    ext_lo, ext_hi = lo - span, hi + span
    pct = (value - ext_lo) / (ext_hi - ext_lo) * 100
    return max(2.0, min(98.0, pct))


def kpi_range_card(label, icon, value, unit, lo, hi, ok, series, accent):
    pct = position_percent(value, lo, hi)
    color = "#2ee59d" if ok else "#ff5d73"

    if ok:
        note = "● Within optimal range"
        note_cls = "note-ok"
    elif value < lo:
        note = f"▼ {lo - value:.1f}{unit} below minimum"
        note_cls = "note-bad"
    else:
        note = f"▲ {value - hi:.1f}{unit} above maximum"
        note_cls = "note-bad"

    html(
        f"""
        <div class="kpi" style="--accent:{accent}">
            <div class="kpi-head">
                <div class="kpi-label">{label}</div>
                <div class="kpi-icon">{icon}</div>
            </div>
            <div class="kpi-value">{value:.1f}<span class="kpi-unit">{unit}</span></div>
            <div class="kpi-note {note_cls}">{note}</div>
            <div class="track">
                <div class="zone"></div>
                <div class="marker" style="left:{pct}%; background:{color};"></div>
            </div>
            <div class="track-labels"><span>{lo:.0f}{unit}</span><span>optimal</span><span>{hi:.0f}{unit}</span></div>
            <div class="mini-stats">
                <span>Min <b>{series.min():.1f}</b></span>
                <span>Avg <b>{series.mean():.1f}</b></span>
                <span>Max <b>{series.max():.1f}</b></span>
            </div>
        </div>
        """
    )


def kpi_simple_card(label, icon, value, unit, series, accent, note):
    html(
        f"""
        <div class="kpi" style="--accent:{accent}">
            <div class="kpi-head">
                <div class="kpi-label">{label}</div>
                <div class="kpi-icon">{icon}</div>
            </div>
            <div class="kpi-value">{value:.1f}<span class="kpi-unit">{unit}</span></div>
            <div class="kpi-note note-neutral">{note}</div>
            <div class="mini-stats" style="margin-top:46px;">
                <span>Min <b>{series.min():.1f}</b></span>
                <span>Avg <b>{series.mean():.1f}</b></span>
                <span>Max <b>{series.max():.1f}</b></span>
            </div>
        </div>
        """
    )


def condition_card(name, icon, value_text, required_text, state, extra=""):
    cls = {"ok": "cond-ok", "bad": "cond-bad", "warn": "cond-warn"}[state]
    badge_cls = {"ok": "badge-ok", "bad": "badge-bad", "warn": "badge-warn"}[state]
    badge_txt = {"ok": "OK", "bad": "ABNORMAL", "warn": "N/A"}[state]
    html(
        f"""
        <div class="cond {cls}">
            <div class="cond-top">
                <div class="cond-name">{icon} {name}</div>
                <div class="badge {badge_cls}">{badge_txt}</div>
            </div>
            <div class="cond-val">{value_text}</div>
            <div class="cond-req">{required_text}{extra}</div>
        </div>
        """
    )


PLOT_FONT = dict(family="Inter, sans-serif", color="#eaf1fc")


def base_layout(title, height, y_title):
    return dict(
        title=dict(text=title, font=dict(size=16, color="#eaf1fc"), x=0.02),
        height=height,
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=PLOT_FONT,
        margin=dict(l=20, r=20, t=55, b=20),
        xaxis=dict(gridcolor="rgba(120,150,200,0.10)", zeroline=False),
        yaxis=dict(gridcolor="rgba(120,150,200,0.10)", zeroline=False, title=y_title),
        hovermode="x unified",
        showlegend=False,
    )


def trend_chart(df, column, title, y_title, color, fill_rgba, lo=None, hi=None, height=380):
    fig = go.Figure()

    fig.add_trace(
        go.Scatter(
            x=df["created_at"],
            y=df[column],
            mode="lines+markers",
            name=column,
            line=dict(width=3, color=color, shape="spline", smoothing=0.6),
            marker=dict(size=5, color=color),
            fill="tozeroy" if lo is None else None,
            fillcolor=fill_rgba if lo is None else None,
        )
    )

    if lo is not None and hi is not None:
        fig.add_hrect(
            y0=lo, y1=hi,
            fillcolor="rgba(46,229,157,0.10)",
            line_width=0,
            annotation_text="Optimal zone",
            annotation_position="top left",
            annotation_font=dict(color="#2ee59d", size=11),
        )
        fig.add_hline(y=lo, line_dash="dot", line_color="rgba(46,229,157,0.65)", line_width=1)
        fig.add_hline(y=hi, line_dash="dot", line_color="rgba(46,229,157,0.65)", line_width=1)

    fig.update_layout(**base_layout(title, height, y_title))
    return fig


def gauge_chart(value, lo, hi, title, unit, color):
    span = hi - lo
    axis_lo = lo - span
    axis_hi = hi + span
    in_range = lo <= value <= hi
    bar_color = "#2ee59d" if in_range else "#ff5d73"

    fig = go.Figure(
        go.Indicator(
            mode="gauge+number",
            value=value,
            number=dict(suffix=f" {unit}", font=dict(size=34, color="#eaf1fc")),
            title=dict(text=title, font=dict(size=15, color="#8da2c4")),
            gauge=dict(
                axis=dict(range=[axis_lo, axis_hi], tickcolor="#8da2c4", tickfont=dict(color="#8da2c4", size=10)),
                bar=dict(color=bar_color, thickness=0.28),
                bgcolor="rgba(255,255,255,0.03)",
                borderwidth=0,
                steps=[
                    dict(range=[axis_lo, lo], color="rgba(255,93,115,0.18)"),
                    dict(range=[lo, hi], color="rgba(46,229,157,0.22)"),
                    dict(range=[hi, axis_hi], color="rgba(255,93,115,0.18)"),
                ],
            ),
        )
    )
    fig.update_layout(
        height=270,
        paper_bgcolor="rgba(0,0,0,0)",
        font=PLOT_FONT,
        margin=dict(l=30, r=30, t=60, b=10),
    )
    return fig


def score_gauge(score):
    if score >= 80:
        col = "#2ee59d"
    elif score >= 50:
        col = "#ffb84d"
    else:
        col = "#ff5d73"

    fig = go.Figure(
        go.Indicator(
            mode="gauge+number",
            value=score,
            number=dict(suffix=" %", font=dict(size=34, color="#eaf1fc")),
            title=dict(text="Storage Stability Score", font=dict(size=15, color="#8da2c4")),
            gauge=dict(
                axis=dict(range=[0, 100], tickcolor="#8da2c4", tickfont=dict(color="#8da2c4", size=10)),
                bar=dict(color=col, thickness=0.28),
                bgcolor="rgba(255,255,255,0.03)",
                borderwidth=0,
                steps=[
                    dict(range=[0, 50], color="rgba(255,93,115,0.15)"),
                    dict(range=[50, 80], color="rgba(255,184,77,0.15)"),
                    dict(range=[80, 100], color="rgba(46,229,157,0.18)"),
                ],
            ),
        )
    )
    fig.update_layout(
        height=270,
        paper_bgcolor="rgba(0,0,0,0)",
        font=PLOT_FONT,
        margin=dict(l=30, r=30, t=60, b=10),
    )
    return fig


# =========================================================
# FRUIT DATABASE
# =========================================================

FRUIT_CONFIG = {
    "Banana": {
        "emoji": "🍌",
        "temp_min": 12.0, "temp_max": 15.0,
        "humid_min": 85.0, "humid_max": 95.0,
        "description": "Bananas are stored at warmer temperatures to avoid chilling injury.",
    },
    "Orange": {
        "emoji": "🍊",
        "temp_min": 3.0, "temp_max": 9.0,
        "humid_min": 85.0, "humid_max": 90.0,
        "description": "Oranges require cool storage with relatively high humidity.",
    },
    "Pineapple": {
        "emoji": "🍍",
        "temp_min": 7.0, "temp_max": 13.0,
        "humid_min": 85.0, "humid_max": 90.0,
        "description": "Pineapples require moderate cool storage and high humidity.",
    },
    "Tomato": {
        "emoji": "🍅",
        "temp_min": 10.0, "temp_max": 13.0,
        "humid_min": 85.0, "humid_max": 95.0,
        "description": "Tomatoes are generally stored above typical refrigerator temperatures.",
    },
}


# =========================================================
# CONFIGURATION
# =========================================================

CHANNEL_ID = "3555996"
MODEL_PATH = "/content/fruit_cold_storage_lr/logistic_regression_model/fruit_storage_logistic_regression.joblib"


# =========================================================
# AI MODEL
# =========================================================

@st.cache_resource
def load_model():
    if not os.path.exists(MODEL_PATH):
        return None
    return joblib.load(MODEL_PATH)


model = load_model()


# =========================================================
# SIDEBAR
# =========================================================

with st.sidebar:

    html(
        """
        <div class="brand">
            <div class="brand-logo">🍎</div>
            <div>
                <div class="brand-title">Smart Fruits Guard</div>
                <div class="brand-sub">AIoT Storage Monitoring</div>
            </div>
        </div>
        """
    )

    st.divider()

    html('<div class="side-label">Select fruit</div>')

    fruit = st.selectbox(
        "Fruit",
        list(FRUIT_CONFIG.keys()),
        label_visibility="collapsed",
    )

    fruit_info = FRUIT_CONFIG[fruit]

    st.divider()

    html('<div class="side-label">ThingSpeak</div>')

    read_api_key = st.text_input(
        "Read API Key",
        type="password",
        placeholder="Enter your Read API Key",
    )

    write_api_key = st.text_input(
        "Write API Key",
        type="password",
        placeholder="Enter your Write API Key",
    )

    st.caption(f"Channel ID: {CHANNEL_ID}")

    st.divider()

    html('<div class="side-label">Ideal storage conditions</div>')

    html(
        f"""
        <div class="chip-row">
            <div class="chip"><span class="k">🌡️ Temperature</span>
                <b>{fruit_info['temp_min']:.0f}–{fruit_info['temp_max']:.0f} °C</b></div>
            <div class="chip"><span class="k">💧 Humidity</span>
                <b>{fruit_info['humid_min']:.0f}–{fruit_info['humid_max']:.0f} %</b></div>
        </div>
        """
    )

    st.caption(fruit_info["description"])

    st.divider()

    html('<div class="side-label">AI system</div>')

    if model is not None:
        html('<div class="model-pill model-ok">● ML model loaded</div>')
    else:
        html('<div class="model-pill model-off">● Model file not found</div>')

    st.caption("Dashboard refreshes automatically every 20 seconds.")


# =========================================================
# FRUIT-SPECIFIC LIMITS
# =========================================================

MIN_TEMP = fruit_info["temp_min"]
MAX_TEMP = fruit_info["temp_max"]
MIN_HUMIDITY = fruit_info["humid_min"]
MAX_HUMIDITY = fruit_info["humid_max"]


# =========================================================
# GET THINGSPEAK DATA
# =========================================================

@st.cache_data(ttl=10)
def get_thingspeak_data(channel_id, api_key):

    url = f"https://api.thingspeak.com/channels/{channel_id}/feeds.json"
    params = {"api_key": api_key, "results": 100}

    response = requests.get(url, params=params, timeout=15)
    response.raise_for_status()

    result = response.json()
    feeds = result.get("feeds", [])

    if not feeds:
        raise ValueError("No readings found in ThingSpeak.")

    data = pd.DataFrame(feeds)

    # FIELD 1 = TEMPERATURE | FIELD 2 = HUMIDITY | FIELD 3 = LIGHT | FIELD 4 = CO2
    # FIELD 5 is the dashboard status output; it is not used as a sensor input.
    data["Temperature"] = pd.to_numeric(data.get("field1"), errors="coerce")
    data["Humidity"] = pd.to_numeric(data.get("field2"), errors="coerce")
    data["Light"] = pd.to_numeric(data.get("field3"), errors="coerce")
    data["CO2"] = pd.to_numeric(data.get("field4"), errors="coerce")

    data["created_at"] = pd.to_datetime(data["created_at"], errors="coerce")

    data = data.dropna(subset=["Temperature", "Humidity", "created_at"])

    if data["Light"].isna().all():
        data["Light"] = 0.0
    else:
        data["Light"] = data["Light"].fillna(data["Light"].median())

    if data["CO2"].isna().all():
        data["CO2"] = 0.0
    else:
        data["CO2"] = data["CO2"].fillna(data["CO2"].median())

    data = data.sort_values("created_at").reset_index(drop=True)

    return data


# =========================================================
# SEND FINAL STATUS TO THINGSPEAK FIELD 5
# =========================================================

def send_status_to_thingspeak(write_key, status):

    if not write_key:
        return False, "Write API Key is missing."

    # ThingSpeak field5: NORMAL = 1, ABNORMAL = 0
    status_value = 1 if status == "NORMAL" else 0

    url = "https://api.thingspeak.com/update"
    params = {
        "api_key": write_key,
        "field5": status_value,
    }

    try:
        response = requests.get(url, params=params, timeout=15)
        response.raise_for_status()

        entry_id = response.text.strip()

        # ThingSpeak returns 0 when the update is rejected,
        # commonly because the channel write interval is too short.
        if entry_id == "0" or not entry_id:
            return (
                False,
                "ThingSpeak rejected the field5 update. "
                "The channel may still be within its 15-second write limit. "
                "It will retry on the next dashboard refresh.",
            )

        return True, f"Field5 synchronized successfully (Entry ID: {entry_id})."

    except requests.RequestException as error:
        return False, f"ThingSpeak write error: {error}"


# =========================================================
# REFRESH BUTTON + API KEY CHECK
# =========================================================

if not read_api_key:
    html(
        f"""
        <div class="hero">
            <div class="hero-left">
                <div class="hero-emoji">{fruit_info['emoji']}</div>
                <div>
                    <div class="hero-title">{fruit} Storage Monitoring</div>
                    <div class="hero-sub">👈 Enter your ThingSpeak Read API Key in the sidebar to start monitoring.</div>
                </div>
            </div>
        </div>
        """
    )
    st.stop()


try:
    df = get_thingspeak_data(CHANNEL_ID, read_api_key)
except Exception as e:
    st.error(f"ThingSpeak connection error: {e}")
    st.stop()

if df.empty:
    st.warning("No valid sensor readings available.")
    st.stop()


# =========================================================
# LATEST READING
# =========================================================

latest = df.iloc[-1]

temperature = float(latest["Temperature"])
humidity = float(latest["Humidity"])
light = float(latest["Light"])
co2 = float(latest["CO2"])
last_update = latest["created_at"]


# =========================================================
# AI PREDICTION (DISPLAY ONLY)
# =========================================================

rf_prediction = "N/A"

if model is not None:
    try:
        model_input = pd.DataFrame(
            [[temperature, humidity]],
            columns=["Temperature", "Humidity"],
        )
        pred = model.predict(model_input)[0]

        if pred == 1:
            rf_prediction = "NORMAL"
        elif pred == 0:
            rf_prediction = "ABNORMAL"
        else:
            rf_prediction = str(pred)

    except Exception:
        try:
            pred = model.predict([[temperature, humidity]])[0]

            if pred == 1:
                rf_prediction = "NORMAL"
            elif pred == 0:
                rf_prediction = "ABNORMAL"
            else:
                rf_prediction = str(pred)

        except Exception:
            rf_prediction = "ERROR"


# =========================================================
# CONDITION CHECK + FINAL STATUS
# =========================================================

temperature_ok = MIN_TEMP <= temperature <= MAX_TEMP
humidity_ok = MIN_HUMIDITY <= humidity <= MAX_HUMIDITY

# IMPORTANT:
# The final storage status depends ONLY on the selected fruit's
# temperature and humidity limits. The AI prediction is display-only.
if temperature_ok and humidity_ok:
    final_status = "NORMAL"
else:
    final_status = "ABNORMAL"


# =========================================================
# FIELD 5 SYNCHRONIZATION
# =========================================================

# Send field5 only when the final status changes or when a previous
# attempt failed. This avoids unnecessary writes to the ThingSpeak channel.
if "last_successful_field5_status" not in st.session_state:
    st.session_state.last_successful_field5_status = None

if "last_field5_attempt_time" not in st.session_state:
    st.session_state.last_field5_attempt_time = 0.0

if "field5_sync_message" not in st.session_state:
    st.session_state.field5_sync_message = "Waiting for Write API Key."

if "field5_sync_success" not in st.session_state:
    st.session_state.field5_sync_success = False

if not write_api_key:
    st.session_state.field5_sync_success = False
    st.session_state.field5_sync_message = (
        "Enter your ThingSpeak Write API Key to send the final status to field5."
    )

elif st.session_state.last_successful_field5_status != final_status:
    now = time.time()

    # Safety guard for ThingSpeak's minimum 15-second channel write interval.
    if now - st.session_state.last_field5_attempt_time >= 16:
        st.session_state.last_field5_attempt_time = now

        sync_ok, sync_message = send_status_to_thingspeak(
            write_api_key,
            final_status,
        )

        st.session_state.field5_sync_success = sync_ok
        st.session_state.field5_sync_message = sync_message

        if sync_ok:
            st.session_state.last_successful_field5_status = final_status

    else:
        remaining = 16 - (now - st.session_state.last_field5_attempt_time)
        st.session_state.field5_sync_success = False
        st.session_state.field5_sync_message = (
            f"Waiting {remaining:.0f} seconds before retrying field5 "
            "to respect ThingSpeak's write interval."
        )

else:
    st.session_state.field5_sync_success = True
    st.session_state.field5_sync_message = (
        f"Field5 already synchronized: {final_status} "
        f"({1 if final_status == 'NORMAL' else 0})."
    )


# Historical status is also calculated only from temperature and humidity.
df["Status"] = (
    df["Temperature"].between(MIN_TEMP, MAX_TEMP)
    & df["Humidity"].between(MIN_HUMIDITY, MAX_HUMIDITY)
).map({True: "NORMAL", False: "ABNORMAL"})

stability_score = float((df["Status"] == "NORMAL").mean() * 100)


# =========================================================
# HERO HEADER
# =========================================================

if final_status == "NORMAL":
    pill = '<div class="status-pill pill-ok"><span class="dot dot-ok"></span>STORAGE NORMAL</div>'
else:
    pill = '<div class="status-pill pill-bad"><span class="dot dot-bad"></span>STORAGE ABNORMAL</div>'

html(
    f"""
    <div class="hero">
        <div class="hero-left">
            <div class="hero-emoji">{fruit_info['emoji']}</div>
            <div>
                <div class="live-tag"><span class="dot dot-ok"></span>LIVE</div>
                <div class="hero-title">{fruit} Storage Monitoring</div>
                <div class="hero-sub">Real-time AI + IoT monitoring • Last update {last_update.strftime('%Y-%m-%d %H:%M:%S')}</div>
            </div>
        </div>
        <div>{pill}</div>
    </div>
    """
)

if st.session_state.field5_sync_success:
    st.success(
        f"ThingSpeak field5 synchronized: {final_status} "
        f"({1 if final_status == 'NORMAL' else 0})."
    )
else:
    st.warning(st.session_state.field5_sync_message)


# =========================================================
# KPI OVERVIEW
# =========================================================

section(f"{fruit} Storage Overview", "latest sensor readings")

k1, k2, k3, k4 = st.columns(4)

with k1:
    kpi_range_card(
        "Temperature", "🌡️", temperature, " °C",
        MIN_TEMP, MAX_TEMP, temperature_ok, df["Temperature"], "#4da3ff",
    )

with k2:
    kpi_range_card(
        "Humidity", "💧", humidity, " %",
        MIN_HUMIDITY, MAX_HUMIDITY, humidity_ok, df["Humidity"], "#2ee59d",
    )

with k3:
    kpi_simple_card("Light", "💡", light, "", df["Light"], "#ffb84d", "Monitored separately")

with k4:
    kpi_simple_card("CO₂ / Gas", "🫧", co2, " ppm", df["CO2"], "#a78bfa", "Monitored separately")


# =========================================================
# GAUGES
# =========================================================

section("Live Gauges", "position inside the optimal zone")

g1, g2, g3 = st.columns(3)

with g1:
    st.plotly_chart(
        gauge_chart(temperature, MIN_TEMP, MAX_TEMP, "Temperature", "°C", "#4da3ff"),
        use_container_width=True,
    )

with g2:
    st.plotly_chart(
        gauge_chart(humidity, MIN_HUMIDITY, MAX_HUMIDITY, "Humidity", "%", "#2ee59d"),
        use_container_width=True,
    )

with g3:
    st.plotly_chart(score_gauge(stability_score), use_container_width=True)


# =========================================================
# CONDITION CARDS
# =========================================================

section("Current Storage Conditions", "temperature • humidity")

cond1, cond2 = st.columns(2)

with cond1:
    condition_card(
        "Temperature", "🌡️", f"{temperature:.1f} °C",
        f"Required: {MIN_TEMP:.0f}–{MAX_TEMP:.0f} °C",
        "ok" if temperature_ok else "bad",
    )

with cond2:
    condition_card(
        "Humidity", "💧", f"{humidity:.1f} %",
        f"Required: {MIN_HUMIDITY:.0f}–{MAX_HUMIDITY:.0f} %",
        "ok" if humidity_ok else "bad",
    )

# =========================================================
# STORAGE REFERENCE
# =========================================================

section(f"{fruit} Storage Reference")

r1, r2, r3 = st.columns(3)

with r1:
    html(
        f"""
        <div class="ref-card">
            <div class="t">🌡️ Optimal temperature</div>
            <div class="v">{MIN_TEMP:.0f} – {MAX_TEMP:.0f} °C</div>
        </div>
        """
    )

with r2:
    html(
        f"""
        <div class="ref-card">
            <div class="t">💧 Optimal humidity</div>
            <div class="v">{MIN_HUMIDITY:.0f} – {MAX_HUMIDITY:.0f} %</div>
        </div>
        """
    )

with r3:
    html(
        f"""
        <div class="ref-card">
            <div class="t">{fruit_info['emoji']} Storage note</div>
            <div class="d">{fruit_info['description']}</div>
        </div>
        """
    )


# =========================================================
# SENSOR TRENDS
# =========================================================

section(f"{fruit} Sensor Trends", "last 100 readings")

tab_main, tab_env = st.tabs(["🌡️💧 Temperature & Humidity", "💡🫧 Light & CO₂"])

with tab_main:
    c1, c2 = st.columns(2)

    with c1:
        st.plotly_chart(
            trend_chart(
                df, "Temperature", f"{fruit} Temperature History", "Temperature (°C)",
                "#4da3ff", None, MIN_TEMP, MAX_TEMP,
            ),
            use_container_width=True,
        )

    with c2:
        st.plotly_chart(
            trend_chart(
                df, "Humidity", f"{fruit} Humidity History", "Humidity (%)",
                "#2ee59d", None, MIN_HUMIDITY, MAX_HUMIDITY,
            ),
            use_container_width=True,
        )

with tab_env:
    c3, c4 = st.columns(2)

    with c3:
        st.plotly_chart(
            trend_chart(
                df, "Light", "Light History", "Light",
                "#ffb84d", "rgba(255,184,77,0.12)", height=360,
            ),
            use_container_width=True,
        )

    with c4:
        st.plotly_chart(
            trend_chart(
                df, "CO2", "CO₂ / Gas History", "CO₂ (ppm)",
                "#a78bfa", "rgba(167,139,250,0.12)", height=360,
            ),
            use_container_width=True,
        )


# =========================================================
# SMART ALERTS
# =========================================================

section("Smart Alerts", "active warnings")

alerts = []

if not temperature_ok:
    if temperature < MIN_TEMP:
        alerts.append(f"🌡️ Temperature is too LOW for {fruit}.")
    else:
        alerts.append(f"🌡️ Temperature is too HIGH for {fruit}.")

if not humidity_ok:
    if humidity < MIN_HUMIDITY:
        alerts.append(f"💧 Humidity is too LOW for {fruit}.")
    else:
        alerts.append(f"💧 Humidity is too HIGH for {fruit}.")

if rf_prediction == "ABNORMAL":
    alerts.append("🤖 AI model detected an abnormal condition (AI alert only).")

if len(alerts) == 0:
    html(
        f"""
        <div class="alert alert-ok">🟢 No active alerts. {fruit} storage conditions are currently suitable.</div>
        """
    )
else:
    for alert in alerts:
        html(f'<div class="alert alert-bad">{alert}</div>')


# =========================================================
# RECENT DATA
# =========================================================

section("Recent Sensor Data", "latest 10 readings")

display_df = (
    df[["created_at", "Temperature", "Humidity", "Light", "CO2", "Status"]]
    .tail(10)
    .sort_values("created_at", ascending=False)
    .copy()
)

display_df["created_at"] = display_df["created_at"].dt.strftime("%Y-%m-%d %H:%M:%S")

display_df.columns = [
    "Time",
    "Temperature (°C)",
    "Humidity (%)",
    "Light",
    "CO₂ (ppm)",
    "Status",
]


def color_status(val):
    if val == "NORMAL":
        return "color: #2ee59d; font-weight: 700;"
    return "color: #ff5d73; font-weight: 700;"


styled = display_df.style.map(color_status, subset=["Status"]).format(
    {
        "Temperature (°C)": "{:.2f}",
        "Humidity (%)": "{:.2f}",
        "Light": "{:.2f}",
        "CO₂ (ppm)": "{:.2f}",
    }
)

st.dataframe(styled, use_container_width=True, hide_index=True)


# =========================================================
# CURRENT AI INPUT
# =========================================================

with st.expander("🔎 Show data currently used by the AI"):

    ai_input_display = pd.DataFrame(
        {
            "Fruit": [fruit],
            "Temperature": [temperature],
            "Humidity": [humidity],
            "Light": [light],
            "CO2": [co2],
        }
    )

    st.dataframe(ai_input_display, use_container_width=True, hide_index=True)

    st.caption(
        "The current RF model is trained with Temperature and Humidity. "
        "Light and CO₂ are displayed and monitored separately. "
        "The AI prediction does not determine the final storage status."
    )


# =========================================================
# FOOTER
# =========================================================

st.divider()

html(
    f"""
    <div class="footer">
        🍎 AIoT Smart Fruits Guard • {fruit} Monitoring<br>
        Last sensor update: {last_update.strftime('%Y-%m-%d %H:%M:%S')} • Auto-refresh: 20 seconds<br>
        ThingSpeak field5: NORMAL = 1 • ABNORMAL = 0
    </div>
    """
)
