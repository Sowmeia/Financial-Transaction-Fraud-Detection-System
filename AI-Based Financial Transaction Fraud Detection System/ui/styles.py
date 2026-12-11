"""Modern dark navy, purple, and blue CSS theme for Sentinel Fraud Intelligence."""

import streamlit as st


CUSTOM_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;500;600&family=Plus+Jakarta+Sans:wght@400;500;600;700;800&family=Space+Grotesk:wght@600;700&display=swap');

:root {
    --bg-canvas: #070b18;
    --bg-surface: #0d1428;
    --bg-elevated: #131c38;
    --bg-sidebar: #090f22;
    --border-subtle: rgba(99, 102, 241, 0.22);
    --border-hover: rgba(139, 92, 246, 0.52);
    --text-primary: #f1f5f9;
    --text-secondary: #94a3b8;
    --text-muted: #64748b;
    --accent-indigo: #6366f1;
    --accent-purple: #8b5cf6;
    --accent-blue: #38bdf8;
    --danger: #fb7185;
    --danger-bg: rgba(244, 63, 94, 0.14);
    --danger-border: rgba(251, 113, 133, 0.42);
    --warning: #fbbf24;
    --warning-bg: rgba(245, 158, 11, 0.14);
    --warning-border: rgba(251, 191, 36, 0.40);
    --success: #34d399;
    --success-bg: rgba(16, 185, 129, 0.14);
    --success-border: rgba(52, 211, 153, 0.40);
    --radius-sm: 8px;
    --radius-md: 12px;
    --radius-lg: 16px;
}

@keyframes fadeSlideIn {
    from { opacity: 0; transform: translateY(8px); }
    to { opacity: 1; transform: translateY(0); }
}

@keyframes pulseRing {
    0% { box-shadow: 0 0 0 0 rgba(56, 189, 248, 0.55); }
    70% { box-shadow: 0 0 0 7px rgba(56, 189, 248, 0); }
    100% { box-shadow: 0 0 0 0 rgba(56, 189, 248, 0); }
}

@keyframes dangerPulse {
    0% { box-shadow: 0 0 0 0 rgba(251, 113, 133, 0.55); }
    70% { box-shadow: 0 0 0 8px rgba(251, 113, 133, 0); }
    100% { box-shadow: 0 0 0 0 rgba(251, 113, 133, 0); }
}

/* Global canvas */
.stApp {
    background:
        radial-gradient(circle at 12% 8%, rgba(99, 102, 241, 0.16) 0%, transparent 42%),
        radial-gradient(circle at 88% 12%, rgba(139, 92, 246, 0.14) 0%, transparent 38%),
        radial-gradient(circle at 50% 95%, rgba(56, 189, 248, 0.08) 0%, transparent 45%),
        var(--bg-canvas);
    color: var(--text-primary);
    font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
}

[data-testid="stHeader"],
[data-testid="stToolbar"] {
    background: transparent !important;
}

.main .block-container {
    padding-top: 1.5rem;
    padding-bottom: 3rem;
    max-width: 1400px;
}

h1, h2, h3, h4 {
    font-family: 'Space Grotesk', 'Plus Jakarta Sans', sans-serif;
    letter-spacing: -0.025em;
    color: var(--text-primary);
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #090f22 0%, #0b1126 60%, #0e132d 100%);
    border-right: 1px solid var(--border-subtle);
}

[data-testid="stSidebar"] .block-container {
    padding-top: 1.25rem;
}

.sidebar-brand {
    display: flex;
    align-items: center;
    gap: 12px;
    padding: 12px 14px;
    border-radius: var(--radius-md);
    background: linear-gradient(135deg, rgba(99, 102, 241, 0.20), rgba(139, 92, 246, 0.12));
    border: 1px solid rgba(139, 92, 246, 0.34);
    margin-bottom: 14px;
}

.sidebar-brand-icon {
    width: 38px;
    height: 38px;
    border-radius: 10px;
    background: linear-gradient(135deg, #6366f1 0%, #8b5cf6 55%, #38bdf8 100%);
    display: flex;
    align-items: center;
    justify-content: center;
    flex-shrink: 0;
    box-shadow: 0 6px 18px rgba(99, 102, 241, 0.38);
}

.sidebar-brand-title {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 1.02rem;
    font-weight: 700;
    color: var(--text-primary);
    line-height: 1.15;
    letter-spacing: 0.02em;
}

.sidebar-brand-sub {
    font-size: 0.72rem;
    color: #a5b4fc;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    font-weight: 600;
}

.sidebar-user-card {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 10px;
    padding: 10px 12px;
    border-radius: var(--radius-md);
    background: rgba(19, 28, 56, 0.72);
    border: 1px solid var(--border-subtle);
    margin-bottom: 14px;
}

.sidebar-avatar {
    width: 34px;
    height: 34px;
    border-radius: 50%;
    background: linear-gradient(135deg, #4f46e5, #0ea5e9);
    display: flex;
    align-items: center;
    justify-content: center;
    font-weight: 700;
    font-size: 0.85rem;
    color: #ffffff;
    flex-shrink: 0;
}

.sidebar-user-name {
    font-size: 0.88rem;
    font-weight: 700;
    color: var(--text-primary);
    line-height: 1.2;
}

.sidebar-role-pill {
    display: inline-block;
    font-size: 0.68rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    color: #c4b5fd;
    background: rgba(139, 92, 246, 0.18);
    border: 1px solid rgba(139, 92, 246, 0.35);
    border-radius: 999px;
    padding: 2px 8px;
}

.nav-section-title {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.67rem;
    font-weight: 600;
    letter-spacing: 0.14em;
    text-transform: uppercase;
    color: var(--text-muted);
    margin: 14px 4px 6px 4px;
}

/* Sidebar navigation buttons */
[data-testid="stSidebar"] div.stButton > button {
    width: 100%;
    justify-content: flex-start !important;
    text-align: left !important;
    padding: 0.54rem 0.85rem !important;
    border-radius: 10px !important;
    font-size: 0.88rem !important;
    font-weight: 600 !important;
    transition: all 0.18s ease !important;
    margin-bottom: 2px !important;
}

[data-testid="stSidebar"] div.stButton > button[kind="secondary"] {
    background: transparent !important;
    border: 1px solid transparent !important;
    color: #cbd5e1 !important;
}

[data-testid="stSidebar"] div.stButton > button[kind="secondary"]:hover {
    background: rgba(99, 102, 241, 0.14) !important;
    border-color: rgba(99, 102, 241, 0.28) !important;
    color: #ffffff !important;
    transform: translateX(3px);
}

[data-testid="stSidebar"] div.stButton > button[kind="primary"] {
    background: linear-gradient(90deg, rgba(99, 102, 241, 0.92) 0%, rgba(139, 92, 246, 0.90) 100%) !important;
    border: 1px solid rgba(165, 180, 252, 0.45) !important;
    color: #ffffff !important;
    box-shadow: 0 6px 18px rgba(99, 102, 241, 0.34) !important;
}

[data-testid="stSidebar"] div.stButton > button[kind="primary"]:hover {
    filter: brightness(1.07);
    transform: translateX(2px);
}

/* Page hero header */
.hero-banner {
    background: linear-gradient(135deg, rgba(19, 28, 56, 0.92) 0%, rgba(13, 20, 40, 0.96) 65%, rgba(49, 46, 129, 0.36) 100%);
    border: 1px solid var(--border-subtle);
    border-radius: var(--radius-lg);
    padding: 22px 26px;
    margin-bottom: 22px;
    position: relative;
    overflow: hidden;
    animation: fadeSlideIn 0.35s ease-out;
}

.hero-banner::after {
    content: "";
    position: absolute;
    top: 0;
    left: 0;
    right: 0;
    height: 2px;
    background: linear-gradient(90deg, #38bdf8 0%, #6366f1 50%, #8b5cf6 100%);
}

.eyebrow {
    color: var(--accent-blue);
    letter-spacing: 0.16em;
    text-transform: uppercase;
    font-size: 0.72rem;
    font-weight: 700;
    font-family: 'JetBrains Mono', monospace;
}

.hero-banner h1 {
    font-size: 2.05rem;
    line-height: 1.15;
    margin: 0.35rem 0 0.4rem 0;
    background: linear-gradient(90deg, #f8fafc 0%, #c7d2fe 70%, #7dd3fc 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.hero-banner p {
    color: var(--text-secondary);
    max-width: 72ch;
    line-height: 1.55;
    margin: 0;
    font-size: 0.95rem;
}

.section-kicker {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.72rem;
    font-weight: 600;
    letter-spacing: 0.14em;
    text-transform: uppercase;
    color: #a5b4fc;
    margin: 20px 0 10px 0;
    display: flex;
    align-items: center;
    gap: 8px;
}

.section-kicker::before {
    content: "";
    width: 14px;
    height: 2px;
    border-radius: 2px;
    background: linear-gradient(90deg, #38bdf8, #8b5cf6);
    display: inline-block;
}

/* Stylish KPI cards */
.kpi-card {
    background: linear-gradient(145deg, rgba(19, 28, 56, 0.95) 0%, rgba(13, 20, 40, 0.98) 100%);
    border: 1px solid var(--border-subtle);
    border-radius: var(--radius-md);
    padding: 18px 20px;
    position: relative;
    overflow: hidden;
    transition: transform 0.2s ease, border-color 0.2s ease, box-shadow 0.2s ease;
    animation: fadeSlideIn 0.35s ease-out;
    min-height: 126px;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
}

.kpi-card:hover {
    transform: translateY(-2px);
    border-color: var(--border-hover);
    box-shadow: 0 12px 28px rgba(7, 11, 24, 0.55);
}

.kpi-card::before {
    content: "";
    position: absolute;
    top: 0;
    left: 0;
    right: 0;
    height: 3px;
    background: linear-gradient(90deg, #6366f1, #38bdf8);
}

.kpi-card.kpi-fraud::before {
    background: linear-gradient(90deg, #f43f5e, #fb7185);
}

.kpi-card.kpi-legit::before {
    background: linear-gradient(90deg, #10b981, #38bdf8);
}

.kpi-card.kpi-purple::before {
    background: linear-gradient(90deg, #8b5cf6, #6366f1);
}

.kpi-card.kpi-amber::before {
    background: linear-gradient(90deg, #f59e0b, #fbbf24);
}

.kpi-top {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 10px;
}

.kpi-label {
    color: var(--text-secondary);
    font-size: 0.78rem;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.06em;
}

.kpi-icon {
    width: 34px;
    height: 34px;
    border-radius: 9px;
    display: flex;
    align-items: center;
    justify-content: center;
    background: rgba(99, 102, 241, 0.16);
    border: 1px solid rgba(99, 102, 241, 0.32);
    color: #a5b4fc;
}

.kpi-fraud .kpi-icon {
    background: rgba(244, 63, 94, 0.16);
    border-color: rgba(251, 113, 133, 0.35);
    color: #fda4af;
}

.kpi-legit .kpi-icon {
    background: rgba(16, 185, 129, 0.16);
    border-color: rgba(52, 211, 153, 0.35);
    color: #6ee7b7;
}

.kpi-amber .kpi-icon {
    background: rgba(245, 158, 11, 0.16);
    border-color: rgba(251, 191, 36, 0.35);
    color: #fcd34d;
}

.kpi-value {
    font-family: 'JetBrains Mono', monospace;
    font-size: 1.85rem;
    font-weight: 700;
    color: var(--text-primary);
    font-variant-numeric: tabular-nums;
    line-height: 1.15;
    margin: 8px 0 4px 0;
}

.kpi-sub {
    font-size: 0.76rem;
    color: var(--text-secondary);
}

/* Native stMetric enhancements */
[data-testid="stMetric"] {
    background: linear-gradient(145deg, rgba(19, 28, 56, 0.92), rgba(13, 20, 40, 0.96));
    border: 1px solid var(--border-subtle);
    padding: 16px 18px;
    border-radius: var(--radius-md);
    min-height: 112px;
    transition: border-color 0.2s ease, transform 0.2s ease;
}

[data-testid="stMetric"]:hover {
    border-color: var(--border-hover);
    transform: translateY(-2px);
}

[data-testid="stMetricLabel"] {
    color: var(--text-secondary) !important;
    font-size: 0.78rem !important;
    font-weight: 600 !important;
}

[data-testid="stMetricValue"] {
    color: var(--text-primary) !important;
    font-family: 'JetBrains Mono', monospace !important;
    font-size: 1.65rem !important;
    font-variant-numeric: tabular-nums;
}

/* Main content buttons */
.main div.stButton > button,
.main div.stDownloadButton > button,
[data-testid="stFormSubmitButton"] > button {
    border-radius: 10px !important;
    font-weight: 600 !important;
    transition: all 0.2s ease !important;
    padding: 0.55rem 1.15rem !important;
}

.main div.stButton > button[kind="primary"],
[data-testid="stFormSubmitButton"] > button[kind="primary"],
[data-testid="stFormSubmitButton"] > button {
    background: linear-gradient(135deg, #6366f1 0%, #7c3aed 100%) !important;
    border: 1px solid rgba(165, 180, 252, 0.4) !important;
    color: #ffffff !important;
    box-shadow: 0 6px 18px rgba(99, 102, 241, 0.32) !important;
}

.main div.stButton > button[kind="primary"]:hover,
[data-testid="stFormSubmitButton"] > button:hover {
    filter: brightness(1.08);
    transform: translateY(-1px);
    box-shadow: 0 10px 24px rgba(124, 58, 237, 0.42) !important;
}

.main div.stButton > button[kind="secondary"],
.main div.stDownloadButton > button {
    background: rgba(19, 28, 56, 0.85) !important;
    border: 1px solid rgba(99, 102, 241, 0.35) !important;
    color: #e2e8f0 !important;
}

.main div.stButton > button[kind="secondary"]:hover,
.main div.stDownloadButton > button:hover {
    background: rgba(99, 102, 241, 0.20) !important;
    border-color: var(--accent-blue) !important;
    color: #ffffff !important;
    transform: translateY(-1px);
}

/* Containers, Tabs, Inputs, Charts, Tables */
[data-testid="stForm"] {
    background: rgba(13, 20, 40, 0.82);
    border: 1px solid var(--border-subtle);
    border-radius: var(--radius-lg);
    padding: 20px 22px;
}

[data-testid="stPlotlyChart"] {
    background: linear-gradient(165deg, rgba(13, 20, 40, 0.94), rgba(10, 15, 32, 0.98));
    border: 1px solid var(--border-subtle);
    border-radius: var(--radius-md);
    padding: 10px 12px;
    transition: border-color 0.2s ease;
}

[data-testid="stPlotlyChart"]:hover {
    border-color: var(--border-hover);
}

[data-testid="stDataFrame"] {
    border: 1px solid var(--border-subtle);
    border-radius: var(--radius-md);
    overflow: hidden;
}

/* Tabs */
.stTabs [data-baseweb="tab-list"] {
    gap: 8px;
    background: rgba(13, 20, 40, 0.72);
    padding: 6px;
    border-radius: 12px;
    border: 1px solid var(--border-subtle);
}

.stTabs [data-baseweb="tab"] {
    border-radius: 8px;
    color: var(--text-secondary);
    font-weight: 600;
    padding: 8px 16px;
}

.stTabs [aria-selected="true"] {
    background: linear-gradient(135deg, rgba(99, 102, 241, 0.35), rgba(139, 92, 246, 0.35)) !important;
    color: #ffffff !important;
    border: 1px solid rgba(165, 180, 252, 0.35) !important;
}

/* Status line & surface cards */
.statusline {
    display: flex;
    align-items: center;
    flex-wrap: wrap;
    gap: 10px;
    color: #cbd5e1;
    font-size: 0.82rem;
    padding: 11px 15px;
    border: 1px solid var(--border-subtle);
    border-radius: var(--radius-md);
    background: rgba(19, 28, 56, 0.78);
}

.statusdot {
    width: 8px;
    height: 8px;
    border-radius: 50%;
    background: var(--accent-blue);
    display: inline-block;
    animation: pulseRing 2.2s infinite;
}

.surface-card {
    background: linear-gradient(145deg, rgba(19, 28, 56, 0.86), rgba(13, 20, 40, 0.94));
    border: 1px solid var(--border-subtle);
    border-radius: var(--radius-md);
    padding: 18px 20px;
    margin-bottom: 14px;
}

.surface-card h4 {
    margin: 0 0 6px 0;
    font-size: 1rem;
    color: var(--text-primary);
}

.surface-card p {
    margin: 0;
    font-size: 0.86rem;
    color: var(--text-secondary);
    line-height: 1.55;
}

/* Fraud detection result banner */
.result-banner {
    border-radius: var(--radius-lg);
    padding: 22px 24px;
    margin: 14px 0 18px 0;
    animation: fadeSlideIn 0.35s ease-out;
    display: flex;
    align-items: center;
    justify-content: space-between;
    flex-wrap: wrap;
    gap: 16px;
}

.result-banner--fraud {
    background: linear-gradient(135deg, rgba(136, 19, 55, 0.42) 0%, rgba(19, 28, 56, 0.92) 100%);
    border: 1px solid var(--danger-border);
    box-shadow: 0 12px 32px rgba(244, 63, 94, 0.16);
}

.result-banner--safe {
    background: linear-gradient(135deg, rgba(6, 78, 59, 0.38) 0%, rgba(19, 28, 56, 0.92) 100%);
    border: 1px solid var(--success-border);
    box-shadow: 0 12px 32px rgba(16, 185, 129, 0.14);
}

.result-banner-title {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 1.35rem;
    font-weight: 700;
    margin: 4px 0;
}

.result-banner--fraud .result-banner-title { color: #fda4af; }
.result-banner--safe .result-banner-title { color: #6ee7b7; }

.badge-pill {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    padding: 4px 12px;
    border-radius: 999px;
    font-size: 0.74rem;
    font-weight: 700;
    letter-spacing: 0.06em;
    text-transform: uppercase;
}

.badge-high { background: var(--danger-bg); color: #fda4af; border: 1px solid var(--danger-border); }
.badge-medium { background: var(--warning-bg); color: #fcd34d; border: 1px solid var(--warning-border); }
.badge-low { background: var(--success-bg); color: #6ee7b7; border: 1px solid var(--success-border); }

.risk-meter-track {
    width: 100%;
    height: 10px;
    border-radius: 999px;
    background: rgba(148, 163, 184, 0.16);
    overflow: hidden;
    margin-top: 10px;
}

.risk-meter-fill {
    height: 100%;
    border-radius: 999px;
    transition: width 0.5s ease;
}

.panelnote {
    color: var(--text-secondary);
    font-size: 0.84rem;
    line-height: 1.55;
}

.feature-pill-grid {
    display: flex;
    flex-wrap: wrap;
    gap: 10px;
    margin: 10px 0 16px 0;
}

.feature-pill {
    background: rgba(99, 102, 241, 0.14);
    border: 1px solid rgba(99, 102, 241, 0.34);
    border-radius: 10px;
    padding: 10px 14px;
    font-size: 0.82rem;
    color: #e0e7ff;
}

.feature-pill code {
    color: #38bdf8;
    font-family: 'JetBrains Mono', monospace;
    font-weight: 600;
}

footer { visibility: hidden; }

/* Responsive adjustments */
@media (max-width: 992px) {
    .hero-banner { padding: 18px 20px; }
    .hero-banner h1 { font-size: 1.7rem; }
    .kpi-value { font-size: 1.5rem; }
}

@media (max-width: 640px) {
    .main .block-container { padding: 1rem 0.85rem 2.5rem 0.85rem; }
    .hero-banner h1 { font-size: 1.45rem; }
    .kpi-card { min-height: 108px; padding: 14px 16px; }
    .result-banner { padding: 16px; }
}
</style>
"""


def inject_styles():
    """Inject the custom dark navy, purple, and blue theme CSS."""
    st.markdown(CUSTOM_CSS, unsafe_allow_html=True)
