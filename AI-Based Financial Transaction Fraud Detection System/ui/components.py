"""Reusable UI components for Sentinel Fraud Intelligence."""

import html
import plotly.graph_objects as go
import streamlit as st

PALETTE = {
    "fraud": "#fb7185",
    "legit": "#38bdf8",
    "indigo": "#6366f1",
    "purple": "#8b5cf6",
    "amber": "#fbbf24",
    "emerald": "#34d399",
    "grid": "rgba(148, 163, 184, 0.11)",
    "axis": "rgba(99, 102, 241, 0.25)",
}

_SVG_PATHS = {
    "shield": '<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/>',
    "shield_alert": '<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="M12 8v4"/><path d="M12 16h.01"/>',
    "shield_check": '<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="m9 12 2 2 4-4"/>',
    "activity": '<path d="M22 12h-4l-3 9L9 3l-3 9H2"/>',
    "alert": '<path d="m21.73 18-8-14a2 2 0 0 0-3.48 0l-8 14A2 2 0 0 0 4 21h16a2 2 0 0 0 1.73-3Z"/><path d="M12 9v4"/><path d="M12 17h.01"/>',
    "check": '<path d="M22 11.08V12a10 10 0 1 1-5.93-9.14"/><path d="m9 11 3 3L22 4"/>',
    "layers": '<path d="m12.83 2.18a2 2 0 0 0-1.66 0L2.6 6.08a1 1 0 0 0 0 1.83l8.58 3.91a2 2 0 0 0 1.66 0l8.58-3.9a1 1 0 0 0 0-1.83Z"/><path d="m22 17.65-9.17 4.16a2 2 0 0 1-1.66 0L2 17.65"/><path d="m22 12.65-9.17 4.16a2 2 0 0 1-1.66 0L2 12.65"/>',
    "dollar": '<line x1="12" y1="2" x2="12" y2="22"/><path d="M17 5H9.5a3.5 3.5 0 0 0 0 7h5a3.5 3.5 0 0 1 0 7H6"/>',
    "gauge": '<path d="m12 14 4-4"/><path d="M3.34 19a10 10 0 1 1 17.32 0"/>',
    "cpu": '<rect x="4" y="4" width="16" height="16" rx="2"/><rect x="9" y="9" width="6" height="6"/><path d="M15 2v2"/><path d="M15 20v2"/><path d="M2 15h2"/><path d="M2 9h2"/><path d="M20 15h2"/><path d="M20 9h2"/><path d="M9 2v2"/><path d="M9 20v2"/>',
    "lock": '<rect width="18" height="11" x="3" y="11" rx="2" ry="2"/><path d="M7 11V7a5 5 0 0 1 10 0v4"/>',
    "database": '<ellipse cx="12" cy="5" rx="9" ry="3"/><path d="M3 5V19A9 3 0 0 0 21 19V5"/><path d="M3 12A9 3 0 0 0 21 12"/>',
}


def svg_icon(name, size=18, color="currentColor"):
    """Return an inline crisp Lucide-style SVG icon."""
    paths = _SVG_PATHS.get(name, _SVG_PATHS["activity"])
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" '
        f'viewBox="0 0 24 24" fill="none" stroke="{color}" stroke-width="2" '
        f'stroke-linecap="round" stroke-linejoin="round">{paths}</svg>'
    )


def render_page_header(kicker, title, desc=""):
    """Render the gradient hero banner for a page."""
    safe_kicker = html.escape(str(kicker))
    safe_title = html.escape(str(title))
    safe_desc = html.escape(str(desc))
    st.markdown(
        f'<div class="hero-banner">'
        f'<div class="eyebrow">{safe_kicker}</div>'
        f'<h1>{safe_title}</h1>'
        f'<p>{safe_desc}</p>'
        f'</div>',
        unsafe_allow_html=True,
    )


def render_kpi_card(label, value, subtext="", variant="total", icon_name="activity"):
    """Render a stylish KPI metric card."""
    variant_cls = {
        "total": "",
        "fraud": "kpi-fraud",
        "legit": "kpi-legit",
        "purple": "kpi-purple",
        "amber": "kpi-amber",
    }.get(variant, "")
    icon_svg = svg_icon(icon_name, size=18)
    safe_label = html.escape(str(label))
    safe_value = html.escape(str(value))
    safe_sub = html.escape(str(subtext))
    return (
        f'<div class="kpi-card {variant_cls}">'
        f'<div class="kpi-top">'
        f'<span class="kpi-label">{safe_label}</span>'
        f'<span class="kpi-icon">{icon_svg}</span>'
        f'</div>'
        f'<div class="kpi-value">{safe_value}</div>'
        f'<div class="kpi-sub">{safe_sub}</div>'
        f'</div>'
    )


def render_sidebar_brand():
    """Render the Sentinel brand header inside the sidebar."""
    logo = svg_icon("shield_check", size=20, color="#ffffff")
    st.markdown(
        f'<div class="sidebar-brand">'
        f'<div class="sidebar-brand-icon">{logo}</div>'
        f'<div>'
        f'<div class="sidebar-brand-title">SENTINEL</div>'
        f'<div class="sidebar-brand-sub">Fraud Intelligence</div>'
        f'</div>'
        f'</div>',
        unsafe_allow_html=True,
    )


def render_sidebar_user(user):
    """Render the active user profile badge in the sidebar."""
    uname = html.escape(str(user.get("Username", "User")))
    role = html.escape(str(user.get("Role", "User")))
    initial = html.escape(uname[:1].upper() if uname else "U")
    st.markdown(
        f'<div class="sidebar-user-card">'
        f'<div style="display:flex;align-items:center;gap:10px;min-width:0;">'
        f'<div class="sidebar-avatar">{initial}</div>'
        f'<div style="min-width:0;">'
        f'<div class="sidebar-user-name">{uname}</div>'
        f'<span class="sidebar-role-pill">{role}</span>'
        f'</div>'
        f'</div>'
        f'</div>',
        unsafe_allow_html=True,
    )


NAV_SECTIONS = [
    (
        "Overview",
        [
            ("Dashboard", ":material/dashboard:"),
        ],
    ),
    (
        "Data & ML Pipeline",
        [
            ("Dataset Upload", ":material/upload_file:"),
            ("Preprocessing", ":material/cleaning_services:"),
            ("Exploratory Analysis", ":material/analytics:"),
            ("Feature Engineering", ":material/tune:"),
            ("Model Training", ":material/model_training:"),
        ],
    ),
    (
        "Detection & Operations",
        [
            ("Fraud Detection", ":material/shield:"),
            ("Fraud Alerts", ":material/notifications_active:"),
            ("Transaction History", ":material/receipt_long:"),
            ("Reports", ":material/summarize:"),
        ],
    ),
]

ADMIN_SECTION = (
    "Administration",
    [
        ("User Management", ":material/manage_accounts:"),
        ("Settings", ":material/settings:"),
    ],
)


def render_sidebar_nav(current_page, is_admin):
    """Render categorized sidebar navigation while preserving exact page names."""
    sections = list(NAV_SECTIONS)
    if is_admin:
        sections.append(ADMIN_SECTION)

    selected = current_page
    for section_title, items in sections:
        st.markdown(f'<div class="nav-section-title">{section_title}</div>', unsafe_allow_html=True)
        for page_name, icon in items:
            is_active = page_name == current_page
            if st.button(
                page_name,
                key=f"nav_{page_name}",
                icon=icon,
                type="primary" if is_active else "secondary",
                width="stretch",
            ):
                selected = page_name
    return selected


def render_fraud_result_panel(row, model_name=""):
    """Render visual fraud detection banner, risk meter, and gauge chart."""
    is_fraud = int(row.Predicted_Label) == 1
    risk_score = int(row.Risk_Score)
    risk_cat = str(row.Risk_Category)
    prob_pct = float(row.Prediction_Probability) * 100.0

    banner_cls = "result-banner--fraud" if is_fraud else "result-banner--safe"
    status_icon = svg_icon("shield_alert" if is_fraud else "shield_check", size=28, color="#fda4af" if is_fraud else "#6ee7b7")
    verdict_title = "Potentially Fraudulent Pattern Detected" if is_fraud else "No Fraud Pattern Flagged (Legitimate)"
    verdict_sub = (
        "Elevated risk signal detected. Route this transaction to analyst review before clearing."
        if is_fraud
        else "Transaction features align with normal baseline activity under current model thresholds."
    )

    badge_cls = {"High": "badge-high", "Medium": "badge-medium", "Low": "badge-low"}.get(risk_cat, "badge-low")
    meter_color = (
        "linear-gradient(90deg, #f43f5e, #fb7185)"
        if risk_score > 60
        else ("linear-gradient(90deg, #f59e0b, #fbbf24)" if risk_score > 30 else "linear-gradient(90deg, #10b981, #38bdf8)")
    )

    st.markdown(
        f'<div class="result-banner {banner_cls}">'
        f'<div style="display:flex;align-items:flex-start;gap:14px;flex:1;min-width:260px;">'
        f'<div style="padding:10px;border-radius:12px;background:rgba(15,23,42,0.55);border:1px solid rgba(255,255,255,0.1);">{status_icon}</div>'
        f'<div>'
        f'<div class="eyebrow">PREDICTION RESULT {("· " + html.escape(model_name)) if model_name else ""}</div>'
        f'<div class="result-banner-title">{verdict_title}</div>'
        f'<div class="panelnote">{verdict_sub}</div>'
        f'<div class="risk-meter-track"><div class="risk-meter-fill" style="width:{max(3, min(100, risk_score))}%;background:{meter_color};"></div></div>'
        f'</div>'
        f'</div>'
        f'<div style="text-align:right;">'
        f'<span class="badge-pill {badge_cls}">{html.escape(risk_cat)} Risk</span>'
        f'<div style="font-family:\'JetBrains Mono\',monospace;font-size:1.75rem;font-weight:700;color:#f8fafc;margin-top:8px;">{risk_score}/100</div>'
        f'<div class="panelnote">Probability: {prob_pct:.1f}%</div>'
        f'</div>'
        f'</div>',
        unsafe_allow_html=True,
    )


def risk_gauge_chart(risk_score, height=250):
    """Build a Plotly dark-navy risk score gauge chart."""
    score = int(risk_score)
    bar_color = "#fb7185" if score > 60 else ("#fbbf24" if score > 30 else "#38bdf8")
    fig = go.Figure(
        go.Indicator(
            mode="gauge+number",
            value=score,
            number={"suffix": " / 100", "font": {"family": "JetBrains Mono, monospace", "size": 28, "color": "#f1f5f9"}},
            title={"text": "Model Risk Index", "font": {"family": "Space Grotesk, sans-serif", "size": 15, "color": "#cbd5e1"}},
            gauge={
                "axis": {"range": [0, 100], "tickwidth": 1, "tickcolor": "#64748b", "tickfont": {"color": "#94a3b8"}},
                "bar": {"color": bar_color, "thickness": 0.72},
                "bgcolor": "rgba(15, 23, 42, 0.7)",
                "borderwidth": 1,
                "bordercolor": "rgba(99, 102, 241, 0.3)",
                "steps": [
                    {"range": [0, 30], "color": "rgba(16, 185, 129, 0.16)"},
                    {"range": [30, 60], "color": "rgba(245, 158, 11, 0.16)"},
                    {"range": [60, 100], "color": "rgba(244, 63, 94, 0.18)"},
                ],
                "threshold": {"line": {"color": "#c4b5fd", "width": 3}, "thickness": 0.8, "value": score},
            },
        )
    )
    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        margin={"l": 20, "r": 20, "t": 48, "b": 14},
        height=height,
    )
    return fig


def polish_chart(fig, height=340):
    """Apply consistent dark navy, purple, and blue styling to Plotly charts."""
    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font={"family": "Plus Jakarta Sans, sans-serif", "color": "#cbd5e1", "size": 12},
        title={"font": {"family": "Space Grotesk, sans-serif", "size": 16, "color": "#f1f5f9"}, "x": 0.02, "xanchor": "left"},
        legend={"bgcolor": "rgba(0,0,0,0)", "orientation": "h", "y": 1.1, "x": 0.02, "font": {"color": "#cbd5e1"}},
        margin={"l": 24, "r": 20, "t": 72, "b": 28},
        height=height,
        colorway=["#6366f1", "#38bdf8", "#8b5cf6", "#fb7185", "#34d399", "#fbbf24"],
        hoverlabel={"bgcolor": "#0d1428", "bordercolor": "#6366f1", "font": {"color": "#f1f5f9"}},
    )
    fig.update_xaxes(showgrid=False, zeroline=False, linecolor=PALETTE["axis"], tickfont={"color": "#94a3b8"})
    fig.update_yaxes(showgrid=True, gridcolor=PALETTE["grid"], zeroline=False, linecolor=PALETTE["axis"], tickfont={"color": "#94a3b8"})
    return fig
