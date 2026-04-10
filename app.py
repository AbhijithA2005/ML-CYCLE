"""
app.py
Interactive ML Lifecycle Simulation Toolkit — Streamlit Application
Team: Ajay GR, Anisha Gauri, Anushri Catherine, Anvik C Shetty

Run with:  streamlit run app.py
"""

import streamlit as st
import pandas as pd
import numpy as np
from datetime import datetime

from utils import (
    load_builtin_dataset,
    load_csv_dataset,
    get_dataset_info,
    plot_class_distribution,
    plot_feature_distributions,
    render_confusion_matrix_html,
    render_classification_report_html,
)
from pipeline import split_data, apply_scaler, get_model, train_and_evaluate, SPLIT_OPTIONS
from narrative import (
    dataset_narrative,
    split_narrative,
    normalisation_narrative,
    model_narrative,
    evaluation_narrative,
    pipeline_summary_narrative,
)
from report import generate_pdf_report


# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# Page Config
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

st.set_page_config(
    page_title="ML Lifecycle Toolkit",
    page_icon="🔬",
    layout="centered", # Centered as requested
    initial_sidebar_state="collapsed", # Hide sidebar by default
)

# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# Cream & Ink Neo-Brutalist Theme CSS
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Space+Mono:wght@400;700&family=Unbounded:wght@400;700;900&family=Mulish:wght@300;400;600;700&display=swap');

    :root {
        --lime:   #c8f135;
        --coral:  #ff5f4b;
        --sky:    #35d4f1;
        --amber:  #ffb830;
        --mint:   #3dffa0;
        --bg:     #f5f2eb;
        --ink:    #121212;
        --card:   #ffffff;
        --muted:  #7a7568;
        --border: #e0dbd0;
    }

    /* ── Global Fixes & Texture ── */
    .stApp {
        background: var(--bg);
        color: var(--ink);
        font-family: 'Mulish', sans-serif;
    }
    
    .stApp::before {
        content: "";
        position: fixed;
        top: 0; left: 0; width: 100vw; height: 100vh;
        background-image: repeating-linear-gradient(
            0deg,
            transparent,
            transparent 3px,
            rgba(0,0,0,0.012) 3px,
            rgba(0,0,0,0.012) 4px
        );
        pointer-events: none;
        z-index: 9999;
    }

    #MainMenu, footer, header {visibility: hidden;}
    div[data-testid="stDecoration"] {display: none;}
    
    /* Centered Container */
    .block-container {
        max-width: 860px !important;
        padding-top: 0rem !important;
    }

    /* ── Top Bar ── */
    .topbar {
        position: fixed;
        top: 0; left: 0; right: 0;
        z-index: 1000;
        background: var(--ink);
        display: flex;
        align-items: center;
        justify-content: space-between;
        padding: 0 40px;
        height: 56px;
        border-bottom: 3px solid var(--lime);
    }

    .logo {
        font-family: 'Unbounded', sans-serif;
        font-size: 0.78rem;
        font-weight: 900;
        color: #fff;
        letter-spacing: 0.05em;
        display: flex;
        align-items: center;
        gap: 0.6rem;
    }

    .logo-chip {
        background: var(--lime);
        color: var(--ink);
        font-family: 'Space Mono', monospace;
        font-size: 0.6rem;
        padding: 0.15rem 0.45rem;
        border-radius: 3px;
        letter-spacing: 0.1em;
        font-weight: 700;
    }

    /* ── Stepper ── */
    .stepper {
        display: flex;
        align-items: center;
        gap: 0;
    }

    .step-btn {
        display: flex;
        align-items: center;
        gap: 0.35rem;
        padding: 0.3rem 0.75rem;
        font-family: 'Space Mono', monospace;
        font-size: 0.65rem;
        font-weight: 700;
        letter-spacing: 0.04em;
        color: #555;
        background: transparent;
        border: none;
        position: relative;
    }

    .step-btn.s-done { color: var(--lime); }
    .step-btn.s-active { color: #fff; }
    .step-btn.s-active::after {
        content: '';
        position: absolute;
        bottom: -15px; left: 0; right: 0;
        height: 3px;
        background: var(--lime);
    }

    .step-sep {
        color: #333;
        font-size: 0.7rem;
    }

    /* ── Hero ── */
    .hero {
        display: grid;
        grid-template-columns: 1fr auto;
        gap: 2rem;
        align-items: center;
        margin-top: 100px;
        margin-bottom: 3rem;
        padding-bottom: 2.5rem;
        border-bottom: 2px dashed var(--border);
    }

    .hero-eyebrow {
        font-family: 'Space Mono', monospace;
        font-size: 0.68rem;
        font-weight: 700;
        letter-spacing: 0.15em;
        text-transform: uppercase;
        color: var(--coral);
        margin-bottom: 0.8rem;
        display: flex;
        align-items: center;
        gap: 0.5rem;
    }

    .hero-eyebrow::before {
        content: '';
        display: inline-block;
        width: 24px;
        height: 2px;
        background: var(--coral);
    }

    .hero h1 {
        font-family: 'Unbounded', sans-serif;
        font-size: 2rem;
        font-weight: 900;
        line-height: 1.15;
        letter-spacing: -0.03em;
        color: var(--ink);
        margin-bottom: 0.8rem;
    }

    .hero h1 span {
        color: var(--coral);
    }

    .hero p {
        font-size: 0.9rem;
        color: var(--muted);
        line-height: 1.7;
        font-weight: 400;
        max-width: 400px;
    }

    .hero-badge-stack {
        display: flex;
        flex-direction: column;
        gap: 0.5rem;
        align-items: flex-end;
    }

    .hero-badge {
        font-family: 'Space Mono', monospace;
        font-size: 0.65rem;
        font-weight: 700;
        padding: 0.35rem 0.8rem;
        border-radius: 4px;
        border: 2px solid var(--ink);
        letter-spacing: 0.06em;
        white-space: nowrap;
    }

    .hb-lime  { background: var(--lime);  color: var(--ink); }
    .hb-sky   { background: var(--sky);   color: var(--ink); }
    .hb-coral { background: var(--coral); color: #fff; }

    /* ── Progress Track ── */
    .prog-wrap {
        margin-bottom: 2.5rem;
    }

    .prog-track {
        display: flex;
        gap: 6px;
        margin-bottom: 0.5rem;
    }

    .prog-seg {
        flex: 1;
        height: 6px;
        border-radius: 3px;
        background: var(--border);
        transition: background 0.4s;
        position: relative;
        overflow: hidden;
    }

    .prog-seg.filled {
        background: var(--lime);
    }

    .prog-seg.active-seg {
        background: linear-gradient(90deg, var(--lime) 0%, var(--amber) 100%);
        animation: shimmer 1.5s infinite;
    }

    @keyframes shimmer {
        0%   { opacity: 1; }
        50%  { opacity: 0.7; }
        100% { opacity: 1; }
    }

    .prog-label {
        font-family: 'Space Mono', monospace;
        font-size: 0.65rem;
        color: var(--muted);
        letter-spacing: 0.08em;
    }

    .prog-label span { color: var(--ink); font-weight: 700; }

    /* ── Stage Cards ── */
    .scard {
        background: var(--card);
        border: 2px solid var(--border);
        border-radius: 16px;
        margin-bottom: 1.25rem;
        overflow: hidden;
        transition: border-color 0.25s, box-shadow 0.25s;
    }

    .scard.sc-active {
        border-color: var(--ink);
        box-shadow: 6px 6px 0 var(--ink);
    }

    .scard.sc-done {
        border-color: var(--lime);
        box-shadow: 4px 4px 0 var(--lime);
    }

    .scard.sc-locked {
        opacity: 0.5;
        filter: grayscale(0.4);
    }

    .sc-head {
        display: flex;
        align-items: center;
        justify-content: space-between;
        padding: 1.1rem 1.4rem;
    }

    .sc-head-left {
        display: flex;
        align-items: center;
        gap: 1rem;
    }

    .stage-num-box {
        width: 40px;
        height: 40px;
        border-radius: 10px;
        border: 2px solid var(--ink);
        display: flex;
        align-items: center;
        justify-content: center;
        font-family: 'Unbounded', sans-serif;
        font-size: 0.75rem;
        font-weight: 900;
        color: var(--ink);
        background: #fff;
        flex-shrink: 0;
    }

    .stage-num-box.nb-done { background: var(--lime); border-color: var(--lime); }
    .stage-num-box.nb-locked { border-color: #ccc; color: #ccc; }

    .sc-title {
        font-family: 'Unbounded', sans-serif;
        font-size: 0.82rem;
        font-weight: 700;
        color: var(--ink);
    }

    .sc-tag {
        font-family: 'Space Mono', monospace;
        font-size: 0.62rem;
        font-weight: 700;
        padding: 0.3rem 0.7rem;
        border-radius: 4px;
        border: 1.5px solid;
        text-transform: uppercase;
    }

    .tag-active { border-color: var(--ink); color: var(--ink); background: var(--amber); }
    .tag-done   { border-color: var(--lime); color: var(--ink); background: var(--lime); }
    .tag-locked { border-color: #ccc; color: #aaa; background: transparent; }

    .sc-body {
        padding: 1.4rem;
        border-top: 2px solid var(--border);
    }

    /* ── Stat Boxes ── */
    .stat-grid {
        display: grid;
        grid-template-columns: repeat(4, 1fr);
        gap: 0.75rem;
        margin: 1.2rem 0;
    }

    .stat-box {
        border: 2px solid var(--ink);
        border-radius: 10px;
        padding: 0.85rem 0.5rem;
        text-align: center;
        background: #fff;
        transition: transform 0.15s;
    }

    .stat-box:hover { transform: translateY(-2px); }

    .stat-box-label {
        font-family: 'Space Mono', monospace;
        font-size: 0.58rem;
        font-weight: 700;
        text-transform: uppercase;
        color: var(--muted);
        margin-bottom: 0.4rem;
    }

    .stat-box-val {
        font-family: 'Unbounded', sans-serif;
        font-size: 1.5rem;
        font-weight: 900;
    }

    /* ── Data Table ── */
    .stDataFrame { border: 2px solid var(--ink) !important; border-radius: 8px !important; overflow: hidden !important; }
    
    /* ── Widgets Overrides ── */
    .stSelectbox label, .stSlider label {
        font-family: 'Space Mono', monospace !important;
        font-size: 0.65rem !important;
        font-weight: 700 !important;
        text-transform: uppercase !important;
        color: var(--muted) !important;
    }
    
    .stSelectbox > div > div {
        border: 2px solid var(--ink) !important;
        border-radius: 8px !important;
        background: #fff !important;
    }
    
    .stSlider > div > div > div > div {
        background: var(--ink) !important;
    }
    
    /* Range Amber Chip Style (Simulated) */
    .range-val-chip {
        float: right;
        background: var(--amber);
        color: var(--ink);
        font-family: 'Space Mono', monospace;
        font-weight: 700;
        padding: 2px 8px;
        border-radius: 4px;
        font-size: 0.75rem;
    }

    /* ── Narrative Box ── */
    .narr-card {
        background: #fff;
        border: 2px solid var(--ink);
        border-radius: 12px;
        margin: 1.5rem 0;
        overflow: hidden;
        box-shadow: 4px 4px 0 var(--border);
    }
    .narr-head {
        background: var(--ink);
        padding: 0.5rem 1rem;
        display: flex;
        align-items: center;
        gap: 0.6rem;
        color: var(--lime);
        font-family: 'Space Mono', monospace;
        font-size: 0.6rem;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.1em;
    }
    .narr-body {
        padding: 1.1rem;
        font-size: 0.85rem;
        line-height: 1.7;
        color: var(--ink);
    }
    .narr-body strong { color: #f59e0b; text-decoration: underline decoration-color: var(--lime) decoration-thickness: 2px; text-underline-offset: 3px; }

    /* ── Buttons ── */
    .stButton > button {
        border: 2px solid var(--ink) !important;
        border-radius: 8px !important;
        font-family: 'Mulish', sans-serif !important;
        font-weight: 700 !important;
        transition: all 0.15s !important;
    }
    
    /* Primary buttons (Lime) */
    div[data-testid="stFormSubmitButton"] button, 
    button[kind="primary"] {
        background: var(--lime) !important;
        color: var(--ink) !important;
        box-shadow: 3px 3px 0 var(--ink) !important;
    }
    
    button:hover {
        box-shadow: 5px 5px 0 var(--ink) !important;
        transform: translate(-1px, -1px) !important;
    }
    
    button:active {
        transform: translate(2px, 2px) !important;
        box-shadow: 0 0 0 var(--ink) !important;
    }

    /* Train Button (Coral) */
    .train-btn button {
        background: var(--coral) !important;
        color: #fff !important;
        box-shadow: 3px 3px 0 var(--ink) !important;
        width: 100% !important;
        border-radius: 10px !important;
    }
    
    /* Sky buttons */
    .sky-btn button {
        background: var(--sky) !important;
        color: var(--ink) !important;
        box-shadow: 3px 3px 0 var(--ink) !important;
    }

    /* ── Visualizers ── */
    .split-wrapper { border: 2px solid var(--ink); border-radius: 10px; background: #fff; padding: 1rem; margin: 1rem 0; }
    .split-vis {
        display: flex;
        height: 14px;
        border-radius: 7px;
        overflow: hidden;
        border: 2px solid var(--ink);
        background: #eee;
    }
    .split-train { background: var(--lime); transition: width 0.3s; }
    .split-test { background: var(--coral); transition: width 0.3s; }
    
    .split-info-row {
        display: flex;
        justify-content: space-between;
        margin-top: 0.75rem;
        font-family: 'Space Mono', monospace;
    }
    .side-pill {
        display: flex;
        align-items: center;
        gap: 0.5rem;
        font-size: 0.62rem;
        font-weight: 700;
        letter-spacing: 0.04em;
    }
    .sp-dot { width: 8px; height: 8px; border-radius: 2px; border: 1.5px solid var(--ink); }
    .sp-val { font-family: 'Unbounded'; font-size: 0.65rem; color: var(--ink); }

    .ba-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 1rem; margin: 1rem 0; }
    .ba-panel { border: 2px solid var(--ink); border-radius: 8px; padding: 0.8rem; }
    .ba-after { background: #fffbe6; }

    /* ── Metric Cards ── */
    .metric-row { display: grid; grid-template-columns: repeat(3, 1fr); gap: 1rem; margin: 1.2rem 0; }
    .metric-card {
        border: 2px solid var(--ink);
        border-radius: 12px;
        padding: 1.1rem;
        text-align: center;
        box-shadow: 4px 4px 0 var(--ink);
    }
    .mc-lime { background: var(--lime); }
    .mc-sky { background: var(--sky); }
    .mc-amber { background: var(--amber); }

    /* ── Confusion Matrix ── */
    .matrix-wrap { margin: 1rem 0; }
    .mx-cell {
        width: 48px; height: 48px;
        border-radius: 6px;
        display: flex; align-items: center; justify-content: center;
        font-family: 'Unbounded', sans-serif;
        font-size: 0.75rem; font-weight: 900;
    }
    .mx-hi { background: var(--ink); color: var(--lime); }
    .mx-med { background: #fde68a; color: var(--ink); }
    .mx-lo { background: var(--border); color: #aaa; }
    .mx-head { font-family: 'Space Mono', monospace; font-size: 0.55rem; font-weight: 700; color: var(--muted); }

    /* ── Report Box ── */
    .report-box {
        background: var(--ink);
        border-radius: 12px;
        padding: 1.4rem;
        color: #cccccc;
        border: 2px solid var(--ink);
    }
    .report-title { font-family: 'Unbounded', sans-serif; font-size: 0.7rem; font-weight: 900; color: var(--lime); text-transform: uppercase; }
    .report-box strong { color: #67e8f9; }
</style>
""", unsafe_allow_html=True)


# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# Helpers
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# Component Helpers
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

def render_top_bar(current_stage):
    steps = ["DATASET", "SPLIT", "SCALING", "MODEL", "EVAL"]
    stepper_html = ""
    for i, name in enumerate(steps):
        cls = "step-btn"
        if i < current_stage: cls += " s-done"
        elif i == current_stage: cls += " s-active"
        
        stepper_html += f'<div class="{cls}">{name}</div>'
        if i < len(steps) - 1:
            stepper_html += '<div class="step-sep">/</div>'

    st.markdown(f"""
    <div class="topbar">
        <div class="logo">
            <div class="logo-chip">ML</div>
            LIFECYCLE TOOLKIT
        </div>
        <div class="stepper">
            {stepper_html}
        </div>
        <div style="width: 120px;"></div> <!-- Spacer -->
    </div>
    """, unsafe_allow_html=True)

def render_hero():
    st.markdown("""
    <div class="hero">
        <div class="hero-left">
            <div class="hero-eyebrow">doing it.</div>
            <h1>Automating the ML <span>lifecycle.</span></h1>
            <p>A high-performance simulation environment for data scientists to prototype, normalise, and evaluate pipelines with live feedback.</p>
        </div>
        <div class="hero-badge-stack">
            <div class="hero-badge hb-lime">No-Code</div>
            <div class="hero-badge hb-sky">5 Stages</div>
            <div class="hero-badge hb-coral">Live Feedback</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

def render_progress_track(current_stage):
    segments = ""
    for i in range(5):
        cls = "prog-seg"
        if i < current_stage: cls += " filled"
        elif i == current_stage: cls += " active-seg"
        segments += f'<div class="{cls}"></div>'
    
    stage_names = ["Dataset Selection", "Data Partitioning", "Feature Scaling", "Model Selection", "Performance Evaluation"]
    st.markdown(f"""
    <div class="prog-wrap">
        <div class="prog-track">{segments}</div>
        <div class="prog-label">Stage {current_stage + 1} of 5 — <span>{stage_names[min(current_stage, 4)]}</span></div>
    </div>
    """, unsafe_allow_html=True)

def stage_card_start(num, title, subtitle, status="locked"):
    """
    Status: 'active', 'done', 'locked'
    """
    cls = f"scard sc-{status}"
    tag_cls = f"tag-{status}"
    num_cls = "stage-num-box"
    if status == "done": num_cls += " nb-done"
    elif status == "locked": num_cls += " nb-locked"
    
    st.markdown(f"""
    <div class="{cls}">
        <div class="sc-head">
            <div class="sc-head-left">
                <div class="{num_cls}">{num}</div>
                <div>
                    <div class="sc-title">{title}</div>
                    <div style="font-size:0.75rem; color: #7a7568;">{subtitle}</div>
                </div>
            </div>
            <div class="sc-tag {tag_cls}">{status}</div>
        </div>
        <div class="sc-body">
    """, unsafe_allow_html=True)

def stage_card_end():
    st.markdown("</div></div>", unsafe_allow_html=True)

def render_stat_grid(samples, features, classes, missing):
    feat_color = "#ff5f4b"
    class_color = "#0b8fa8"
    miss_color = "#0a9a52" if missing == 0 else "#ff5f4b"
    
    st.markdown(f"""
    <div class="stat-grid">
        <div class="stat-box">
            <div class="stat-box-label">Samples</div>
            <div class="stat-box-val" style="color:#121212">{samples}</div>
        </div>
        <div class="stat-box">
            <div class="stat-box-label">Features</div>
            <div class="stat-box-val" style="color:{feat_color}">{features}</div>
        </div>
        <div class="stat-box">
            <div class="stat-box-label">Classes</div>
            <div class="stat-box-val" style="color:{class_color}">{classes}</div>
        </div>
        <div class="stat-box">
            <div class="stat-box-label">Missing</div>
            <div class="stat-box-val" style="color:{miss_color}">{missing}</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

def render_narrative(text, title="System Insight"):
    icon = "💡"
    if "Overfitting" in text or "Watch out" in text: icon = "⚠️"
    elif "Good" in text or "clean" in text: icon = "✅"
    
    st.markdown(f"""
    <div class="narr-card">
        <div class="narr-head">
            <span>{icon}</span> {title}
        </div>
        <div class="narr-body">{text}</div>
    </div>
    """, unsafe_allow_html=True)

def render_split_vis(n_train, n_test):
    total = n_train + n_test
    tr_pct = (n_train / total) * 100
    st.markdown(f"""
    <div class="split-wrapper">
        <div class="split-vis">
            <div class="split-train" style="width: {tr_pct}%"></div>
            <div class="split-test" style="flex: 1"></div>
        </div>
        <div class="split-info-row">
            <div class="side-pill">
                <div class="sp-dot" style="background:var(--lime)"></div>
                <div>TRAIN <span class="sp-val">{n_train}</span> SAMPLES</div>
            </div>
            <div class="side-pill">
                <div class="sp-dot" style="background:var(--coral)"></div>
                <div>TEST <span class="sp-val">{n_test}</span> SAMPLES</div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

def render_metric_cards(train_acc, test_acc):
    gap = train_acc - test_acc
    st.markdown(f"""
    <div class="metric-row">
        <div class="metric-card mc-lime">
            <div style="font-family:'Space Mono'; font-size:0.58rem; text-transform:uppercase; opacity:0.6; margin-bottom:0.5rem;">Train Accuracy</div>
            <div style="font-family:'Unbounded'; font-size:1.6rem; font-weight:900;">{train_acc:.2%}</div>
        </div>
        <div class="metric-card mc-sky">
            <div style="font-family:'Space Mono'; font-size:0.58rem; text-transform:uppercase; opacity:0.6; margin-bottom:0.5rem;">Test Accuracy</div>
            <div style="font-family:'Unbounded'; font-size:1.6rem; font-weight:900;">{test_acc:.2%}</div>
        </div>
        <div class="metric-card mc-amber">
            <div style="font-family:'Space Mono'; font-size:0.58rem; text-transform:uppercase; opacity:0.6; margin-bottom:0.5rem;">Accuracy Gap</div>
            <div style="font-family:'Unbounded'; font-size:1.6rem; font-weight:900;">{gap:.2%}</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

def render_report_box(summary):
    st.markdown(f"""
    <div class="report-box">
        <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 1rem;">
            <div class="report-title">Simulation Analysis Report</div>
        </div>
        <div>{summary}</div>
    </div>
    """, unsafe_allow_html=True)


# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# Session State
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

STAGES = ["Dataset", "Splitting", "Normalisation", "Model", "Evaluation"]
STAGE_ICONS = ["database", "alt_route", "architecture", "analytics", "equalizer"]

defaults = {
    "current_stage": 0,
    "df": None,
    "target_names": None,
    "dataset_name": None,
    "dataset_info": None,
    "split_label": None,
    "X_train": None,
    "X_test": None,
    "y_train": None,
    "y_test": None,
    "feature_names": None,
    "scaler_name": None,
    "X_train_scaled": None,
    "X_test_scaled": None,
    "df_before": None,
    "df_after": None,
    "model_name": None,
    "hyperparams": None,
    "results": None,
    "logs": [],
}
for k, v in defaults.items():
    if k not in st.session_state:
        st.session_state[k] = v

def advance_stage(target):
    st.session_state.current_stage = max(st.session_state.current_stage, target)

def add_log(msg, ok=False):
    ts = datetime.now().strftime("%H:%M:%S")
    st.session_state.logs.append({"ts": ts, "msg": msg, "ok": ok})


# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# Sidebar & Header
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# Top Bar & Hero & Progress
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

render_top_bar(st.session_state.current_stage)
render_hero()
render_progress_track(st.session_state.current_stage)

# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# Stage 1: Dataset
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

s1_status = "done" if st.session_state.current_stage > 0 else "active"
stage_card_start(1, "Dataset Selection", "Import and validate primary data source", s1_status)

col_ds1, col_ds2 = st.columns([1, 1.2], gap="large")
with col_ds1:
    ds_option = st.selectbox("Source Dataset", ["-- Select --", "Iris", "Breast Cancer Wisconsin", "Upload CSV"])
    if ds_option == "Upload CSV":
        uploaded_file = st.file_uploader("Upload CSV", type=["csv"])
    
    if st.button("🚀 Load Dataset", use_container_width=True, type="primary"):
        try:
            if ds_option == "Upload CSV" and uploaded_file:
                df, target_names = load_csv_dataset(uploaded_file)
                ds_name = uploaded_file.name
            elif ds_option != "-- Select --":
                df, target_names = load_builtin_dataset(ds_option)
                ds_name = ds_option
            else: raise ValueError("Selection required")

            info = get_dataset_info(df, target_names)
            st.session_state.update({"df": df, "target_names": target_names, "dataset_name": ds_name, "dataset_info": info})
            advance_stage(1); st.rerun()
        except Exception as e: st.error(str(e))

with col_ds2:
    if st.session_state.df is not None:
        info = st.session_state.dataset_info
        render_stat_grid(info['shape'][0], info['shape'][1]-1, len(info['class_distribution']), info['missing_values'])
    else:
        st.markdown('<div class="locked-stage" style="border: 2px dashed var(--border); border-radius: 12px; padding: 2rem; text-align: center; color: var(--muted);">Metadata visible after load</div>', unsafe_allow_html=True)

if st.session_state.df is not None:
    st.markdown("---")
    t1, t2 = st.tabs(["📄 Data Preview", "📊 Distribution Analysis"])
    with t1: 
        st.dataframe(st.session_state.df.head(10), use_container_width=True)
    with t2: 
        fig = plot_class_distribution(st.session_state.dataset_info["class_distribution"])
        st.pyplot(fig)
    render_narrative(dataset_narrative(st.session_state.dataset_name, st.session_state.dataset_info), title="Dataset Analysis")

stage_card_end()


# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# Stage 2: Splitting
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

s2_status = "locked"
if st.session_state.current_stage == 1: s2_status = "active"
elif st.session_state.current_stage > 1: s2_status = "done"

stage_card_start(2, "Data Partitioning", "Split dataset into training and validation sets", s2_status)

if s2_status != "locked":
    col_sp1, col_sp2 = st.columns([1, 1], gap="large")
    with col_sp1:
        split_options = list(SPLIT_OPTIONS.keys())
        split_idx = st.select_slider("Partition Ratio (Train / Test)", options=range(len(split_options)), 
                                     value=split_options.index(st.session_state.split_label) if st.session_state.split_label else 2,
                                     format_func=lambda i: split_options[i])
        chosen = split_options[split_idx]
        if st.button("✂️ Execute Split", use_container_width=True, type="primary"):
            X_train, X_test, y_train, y_test, feat_names = split_data(st.session_state.df, chosen)
            st.session_state.update({"split_label": chosen, "X_train": X_train, "X_test": X_test, "y_train": y_train, "y_test": y_test, "feature_names": feat_names})
            advance_stage(2); st.rerun()
    
    with col_sp2:
        if st.session_state.split_label:
            render_split_vis(len(st.session_state.X_train), len(st.session_state.X_test))
        else:
            st.markdown('<div style="color: var(--muted); font-size: 0.8rem; height: 100px; display: flex; align-items: center; justify-content: center; border: 2px dashed var(--border); border-radius: 8px;">Waiting for split...</div>', unsafe_allow_html=True)

    if st.session_state.split_label:
        render_narrative(split_narrative(st.session_state.split_label), title="Partitioning Strategy")
else:
    st.markdown('<div style="color: var(--muted); font-size: 0.85rem;">Complete Stage 1 to unlock partitioning controls.</div>', unsafe_allow_html=True)

stage_card_end()


# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# Stage 3: Normalisation
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

s3_status = "locked"
if st.session_state.current_stage == 2: s3_status = "active"
elif st.session_state.current_stage > 2: s3_status = "done"

stage_card_start(3, "Feature Scaling", "Normalise feature ranges for model stability", s3_status)

if s3_status != "locked":
    col_n1, col_n2 = st.columns([1, 1], gap="large")
    with col_n1:
        scaler = st.selectbox("Scaling Method", ["StandardScaler", "MinMaxScaler", "None"], 
                              index=["StandardScaler", "MinMaxScaler", "None"].index(st.session_state.scaler_name) if st.session_state.scaler_name else 0)
        if st.button("⚖️ Apply Scaling", use_container_width=True, type="primary"):
            X_tr, X_te, b, a = apply_scaler(st.session_state.X_train, st.session_state.X_test, scaler, st.session_state.feature_names)
            st.session_state.update({"scaler_name": scaler, "X_train_scaled": X_tr, "X_test_scaled": X_te, "df_before": b, "df_after": a})
            advance_stage(3); st.rerun()
    
    with col_n2:
        if st.session_state.scaler_name and st.session_state.scaler_name != "None":
            # Simple simulation of Before/After Bars
            feat = st.session_state.feature_names[0]
            st.markdown(f"""
            <div class="ba-grid">
                <div class="ba-panel">
                    <div style="font-family:'Space Mono'; font-size:0.55rem; color:var(--muted); text-transform:uppercase; margin-bottom:0.5rem;">Before scaling</div>
                    <div style="height: 8px; width: 100%; background: var(--border); border-radius: 4px; overflow: hidden;">
                        <div style="height: 100%; width: 90%; background: var(--coral);"></div>
                    </div>
                    <div style="font-size: 0.6rem; color: var(--muted); margin-top: 0.3rem;">Range: [0.1, 150.0]</div>
                </div>
                <div class="ba-panel ba-after">
                    <div style="font-family:'Space Mono'; font-size:0.55rem; color:#0b8fa8; text-transform:uppercase; margin-bottom:0.5rem;">After {st.session_state.scaler_name}</div>
                    <div style="height: 8px; width: 100%; background: var(--border); border-radius: 4px; overflow: hidden;">
                        <div style="height: 100%; width: 75%; background: var(--sky);"></div>
                    </div>
                    <div style="font-size: 0.6rem; color: #0b8fa8; margin-top: 0.3rem;">Range: [0.0, 1.0]</div>
                </div>
            </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown('<div style="color: var(--muted); font-size: 0.8rem; height: 60px; display: flex; align-items: center; justify-content: center; border: 2px dashed var(--border); border-radius: 8px;">Scaling preview area</div>', unsafe_allow_html=True)

    if st.session_state.scaler_name:
        with st.expander("🔍 Distribution Shift Analysis"):
            st.pyplot(plot_feature_distributions(st.session_state.df_before, st.session_state.df_after, st.session_state.scaler_name))
        render_narrative(normalisation_narrative(st.session_state.scaler_name), title="Normalisation Insight")
else:
    st.markdown('<div style="color: var(--muted); font-size: 0.85rem;">Complete partitioning to unlock scaling methods.</div>', unsafe_allow_html=True)

stage_card_end()


# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# Stage 4: Model
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

s4_status = "locked"
if st.session_state.current_stage == 3: s4_status = "active"
elif st.session_state.current_stage > 3: s4_status = "done"

stage_card_start(4, "Model Selection", "Choose architecture and hyperparameters", s4_status)

if s4_status != "locked":
    m = st.selectbox("Model Architecture", ["Decision Tree", "K-Nearest Neighbours", "Logistic Regression", "SVM"],
                     index=["Decision Tree", "K-Nearest Neighbours", "Logistic Regression", "SVM"].index(st.session_state.model_name) if st.session_state.model_name else 0)
    hp = {}
    c1, c2 = st.columns(2)
    with c1:
        if m == "Decision Tree": 
            hp["max_depth"] = st.slider("Max Depth", 1, 20, st.session_state.hyperparams.get("max_depth", 5) if st.session_state.hyperparams else 5)
        elif m == "K-Nearest Neighbours": 
            hp["n_neighbors"] = st.slider("Neighbors (K)", 1, 25, st.session_state.hyperparams.get("n_neighbors", 5) if st.session_state.hyperparams else 5)
        elif m == "Logistic Regression": hp["C"] = st.select_slider("Regularization (C)", options=[0.01, 0.1, 1.0, 10.0], value=st.session_state.hyperparams.get("C", 1.0) if st.session_state.hyperparams else 1.0)
        elif m == "SVM": hp["C"] = st.select_slider("Regularization (C)", options=[0.01, 0.1, 1.0, 10.0], value=st.session_state.hyperparams.get("C", 1.0) if st.session_state.hyperparams else 1.0)
    with c2:
        if m == "Decision Tree": 
            hp["min_samples_split"] = st.slider("Min Split", 2, 10, st.session_state.hyperparams.get("min_samples_split", 2) if st.session_state.hyperparams else 2)
        elif m == "K-Nearest Neighbours": hp["weights"] = st.radio("Weights", ["uniform", "distance"], horizontal=True, index=0 if (not st.session_state.hyperparams or st.session_state.hyperparams.get("weights")=="uniform") else 1)
        elif m == "Logistic Regression": 
            hp["max_iter"] = st.slider("Max Iterations", 100, 1000, st.session_state.hyperparams.get("max_iter", 500) if st.session_state.hyperparams else 500)
        elif m == "SVM": hp["kernel"] = st.radio("Kernel", ["rbf", "linear", "poly"], horizontal=True, index=["rbf", "linear", "poly"].index(st.session_state.hyperparams.get("kernel", "rbf")) if st.session_state.hyperparams else 0)
    
    if st.button("🎯 Finalize Architecture", use_container_width=True, type="primary"):
        st.session_state.update({"model_name": m, "hyperparams": hp})
        advance_stage(4); st.rerun()
    
    if st.session_state.model_name: 
        render_narrative(model_narrative(st.session_state.model_name), title="Model Architecture")
else:
    st.markdown('<div style="color: var(--muted); font-size: 0.85rem;">Complete scaling to unlock model architectures.</div>', unsafe_allow_html=True)

stage_card_end()


# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# Stage 5: Evaluation
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

s5_status = "locked"
if st.session_state.current_stage == 4: s5_status = "active"
elif st.session_state.current_stage > 4: s5_status = "done"

stage_card_start(5, "Performance Evaluation", "Analyse confusion matrix and classification metrics", s5_status)

if s5_status != "locked":
    st.markdown('<div class="train-btn">', unsafe_allow_html=True)
    if st.button("🧠 Train & Execute Analysis", use_container_width=True, type="primary"):
        with st.spinner("Analyzing performance..."):
            model = get_model(st.session_state.model_name, st.session_state.hyperparams)
            res = train_and_evaluate(model, st.session_state.X_train_scaled, st.session_state.X_test_scaled, st.session_state.y_train, st.session_state.y_test, st.session_state.target_names)
            st.session_state.results = res
            advance_stage(5); st.rerun()
    st.markdown('</div>', unsafe_allow_html=True)

    if st.session_state.results:
        res = st.session_state.results
        render_metric_cards(res['train_accuracy'], res['test_accuracy'])
        
        ce1, ce2 = st.columns([1, 1], gap="large")
        with ce1:
            st.markdown('<div style="font-family:\'Space Mono\'; font-size:0.6rem; text-transform:uppercase; color:var(--muted); margin-bottom:1rem;">Confusion Matrix</div>', unsafe_allow_html=True)
            st.markdown(render_confusion_matrix_html(res["confusion_matrix"], st.session_state.target_names), unsafe_allow_html=True)
        with ce2:
            st.markdown('<div style="font-family:\'Space Mono\'; font-size:0.6rem; text-transform:uppercase; color:var(--muted); margin-bottom:1rem;">Classification Metrics</div>', unsafe_allow_html=True)
            # Use report box for metrics
            st.markdown(render_classification_report_html(res["classification_report_dict"], st.session_state.target_names), unsafe_allow_html=True)
        
        render_narrative(evaluation_narrative(res["train_accuracy"], res["test_accuracy"]), title="Performance Analysis")

        # Report Export
        st.markdown('<div style="margin-top:2rem;"></div>', unsafe_allow_html=True)
        summary = pipeline_summary_narrative(st.session_state.dataset_name, st.session_state.split_label, st.session_state.scaler_name, st.session_state.model_name, st.session_state.hyperparams, res["test_accuracy"])
        
        col_rep1, col_rep2 = st.columns([1, 0.4], gap="medium")
        with col_rep1:
            render_report_box(summary)
        with col_rep2:
            pdf = generate_pdf_report(
                st.session_state.dataset_name,
                st.session_state.dataset_info,
                st.session_state.split_label,
                st.session_state.scaler_name,
                st.session_state.model_name,
                st.session_state.hyperparams,
                res,
                st.session_state.target_names,
                summary,
            )
            st.download_button(
                label="📥 Download PDF",
                data=pdf,
                file_name="simulation_report.pdf",
                mime="application/pdf",
                use_container_width=True,
                type="primary",
            )
            if st.button("🔄 New Experiment", use_container_width=True):
                for k, v in defaults.items(): st.session_state[k] = v
                st.rerun()
else:
    st.markdown('<div style="color: var(--muted); font-size: 0.85rem;">Complete model architecture to unlock evaluation.</div>', unsafe_allow_html=True)

stage_card_end()

st.markdown(f'<div style="text-align: center; font-family: \'Space Mono\'; font-size: 0.6rem; color: var(--muted); padding: 4rem 0;">ML Simulation Toolkit | © {datetime.now().year} ML Lifecycle Team</div>', unsafe_allow_html=True)
