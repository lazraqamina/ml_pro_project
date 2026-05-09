import streamlit as st
import requests
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
import time
import base64

# =========================
# CONFIG PAGE
# =========================
st.set_page_config(
    page_title="AutoML Dashboard Pro",
    layout="wide",
    initial_sidebar_state="expanded",
    page_icon="🤖"
)

# =========================
# CUSTOM LOGO FUNCTION
# =========================
def get_logo_base64():
    """Create a custom SVG logo"""
    svg_logo = """
    <svg width="40" height="40" viewBox="0 0 40 40" fill="none" xmlns="http://www.w3.org/2000/svg">
        <rect width="40" height="40" rx="10" fill="url(#gradient)"/>
        <defs>
            <linearGradient id="gradient" x1="0%" y1="0%" x2="100%" y2="100%">
                <stop offset="0%" style="stop-color:#4f46e5;stop-opacity:1" />
                <stop offset="100%" style="stop-color:#7c3aed;stop-opacity:1" />
            </linearGradient>
        </defs>
        <path d="M12 20L20 12L28 20L20 28L12 20Z" stroke="white" stroke-width="2" fill="none"/>
        <circle cx="20" cy="20" r="3" fill="white"/>
        <line x1="20" y1="12" x2="20" y2="8" stroke="white" stroke-width="2" stroke-linecap="round"/>
        <line x1="20" y1="32" x2="20" y2="28" stroke="white" stroke-width="2" stroke-linecap="round"/>
        <line x1="12" y1="20" x2="8" y2="20" stroke="white" stroke-width="2" stroke-linecap="round"/>
        <line x1="32" y1="20" x2="28" y2="20" stroke="white" stroke-width="2" stroke-linecap="round"/>
    </svg>
    """
    return svg_logo

# =========================
# STYLE PRO - ENTERPRISE DARK MODE
# =========================
st.markdown(f"""
<style>
    /* Main background */
    .stApp {{
        background: linear-gradient(135deg, #0a0c10 0%, #12151c 100%);
    }}
    
    /* Custom fonts */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
    
    html, body, [class*="css"] {{
        font-family: 'Inter', sans-serif;
    }}
    
    /* Header with logo */
    .dashboard-header {{
        display: flex;
        align-items: center;
        gap: 1rem;
        margin-bottom: 1.5rem;
        padding: 1rem;
        background: linear-gradient(135deg, rgba(79,70,229,0.1) 0%, rgba(124,58,237,0.05) 100%);
        border-radius: 1rem;
        border: 1px solid rgba(79,70,229,0.2);
    }}
    
    .logo-container {{
        background: linear-gradient(135deg, #4f46e5 0%, #7c3aed 100%);
        border-radius: 12px;
        padding: 8px;
        display: inline-flex;
        align-items: center;
        justify-content: center;
        box-shadow: 0 4px 12px rgba(79,70,229,0.3);
    }}
    
    /* Cards */
    .kpi-card {{
        background: linear-gradient(135deg, #1e222d 0%, #151922 100%);
        padding: 1.5rem;
        border-radius: 1rem;
        border: 1px solid rgba(255,255,255,0.1);
        box-shadow: 0 4px 6px rgba(0,0,0,0.3);
        transition: transform 0.2s, box-shadow 0.2s;
        position: relative;
        overflow: hidden;
    }}
    
    .kpi-card::before {{
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        height: 3px;
        background: linear-gradient(90deg, #4f46e5, #7c3aed, #ec4899);
    }}
    
    .kpi-card:hover {{
        transform: translateY(-2px);
        box-shadow: 0 8px 12px rgba(0,0,0,0.4);
        border-color: rgba(99,102,241,0.3);
    }}
    
    /* Metric values */
    .metric-value {{
        font-size: 2.5rem;
        font-weight: 700;
        background: linear-gradient(135deg, #fff 0%, #a5b4fc 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin: 0.5rem 0;
    }}
    
    /* Button styles */
    .stButton > button {{
        background: linear-gradient(135deg, #4f46e5 0%, #7c3aed 100%);
        color: white;
        border: none;
        border-radius: 0.5rem;
        padding: 0.6rem 1.5rem;
        font-weight: 600;
        font-size: 0.9rem;
        transition: all 0.3s ease;
        letter-spacing: 0.3px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.2);
    }}
    
    .stButton > button:hover {{
        transform: translateY(-2px);
        box-shadow: 0 6px 16px rgba(79,70,229,0.4);
        background: linear-gradient(135deg, #6366f1 0%, #8b5cf6 100%);
    }}
    
    .stButton > button:active {{
        transform: translateY(0px);
    }}
    
    /* Secondary button */
    .secondary-btn {{
        background: linear-gradient(135deg, #374151 0%, #1f2937 100%) !important;
    }}
    
    .secondary-btn:hover {{
        background: linear-gradient(135deg, #4b5563 0%, #374151 100%) !important;
        box-shadow: 0 4px 12px rgba(0,0,0,0.3) !important;
    }}
    
    /* Danger button */
    .danger-btn {{
        background: linear-gradient(135deg, #dc2626 0%, #991b1b 100%) !important;
    }}
    
    .danger-btn:hover {{
        background: linear-gradient(135deg, #ef4444 0%, #dc2626 100%) !important;
        box-shadow: 0 4px 12px rgba(220,38,38,0.4) !important;
    }}
    
    /* Success button */
    .success-btn {{
        background: linear-gradient(135deg, #10b981 0%, #059669 100%) !important;
    }}
    
    .success-btn:hover {{
        background: linear-gradient(135deg, #34d399 0%, #10b981 100%) !important;
        box-shadow: 0 4px 12px rgba(16,185,129,0.4) !important;
    }}
    
    /* Icon buttons */
    .icon-btn {{
        padding: 0.5rem !important;
        min-width: 40px !important;
        width: 40px !important;
        height: 40px !important;
        border-radius: 0.5rem !important;
        display: inline-flex !important;
        align-items: center !important;
        justify-content: center !important;
    }}
    
    /* Status badges */
    .status-online {{
        background: linear-gradient(135deg, #10b981 0%, #059669 100%);
        color: white;
        padding: 0.25rem 0.75rem;
        border-radius: 9999px;
        font-size: 0.75rem;
        font-weight: 600;
        display: inline-block;
    }}
    
    /* Action buttons container */
    .action-buttons {{
        display: flex;
        gap: 10px;
        margin: 1rem 0;
        flex-wrap: wrap;
    }}
    
    /* Sidebar button customization */
    .sidebar .stButton > button {{
        width: 100%;
        margin: 0.25rem 0;
    }}
    
    /* Floating action button */
    .fab {{
        position: fixed;
        bottom: 20px;
        right: 20px;
        background: linear-gradient(135deg, #4f46e5 0%, #7c3aed 100%);
        width: 56px;
        height: 56px;
        border-radius: 50%;
        display: flex;
        align-items: center;
        justify-content: center;
        cursor: pointer;
        box-shadow: 0 4px 12px rgba(79,70,229,0.4);
        transition: all 0.3s ease;
        z-index: 999;
    }}
    
    .fab:hover {{
        transform: scale(1.1);
        box-shadow: 0 6px 16px rgba(79,70,229,0.6);
    }}
    
    /* Custom tooltips */
    [data-tooltip] {{
        position: relative;
        cursor: pointer;
    }}
    
    [data-tooltip]:before {{
        content: attr(data-tooltip);
        position: absolute;
        bottom: 100%;
        left: 50%;
        transform: translateX(-50%);
        padding: 0.5rem;
        background: #1e222d;
        color: white;
        font-size: 0.75rem;
        border-radius: 0.25rem;
        white-space: nowrap;
        display: none;
        z-index: 1000;
    }}
    
    [data-tooltip]:hover:before {{
        display: block;
    }}
</style>
""", unsafe_allow_html=True)

# =========================
# HEADER WITH LOGO
# =========================
col_logo1, col_logo2 = st.columns([1, 5])
with col_logo1:
    st.markdown(f"""
    <div class="logo-container">
        {get_logo_base64()}
    </div>
    """, unsafe_allow_html=True)
with col_logo2:
    st.markdown("""
    <div>
        <h1 style="margin: 0; font-size: 2rem;">AutoML Streaming Dashboard</h1>
        <p style="margin: 0; color: #a5b4fc;">Enterprise-grade machine learning monitoring</p>
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")

# =========================
# SIDEBAR WITH ENHANCED BUTTONS
# =========================
with st.sidebar:
    st.markdown(f"""
    <div style="text-align: center; padding: 1rem;">
        {get_logo_base64()}
        <h3 style="margin-top: 0.5rem;">AutoML Pro</h3>
        <span class="status-online">● SYSTEM ONLINE</span>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Enhanced sidebar buttons
    st.markdown("### 🎛️ Quick Actions")
    
    col_btn1, col_btn2 = st.columns(2)
    with col_btn1:
        if st.button("🔄 Refresh", use_container_width=True, key="refresh_btn"):
            st.rerun()
    with col_btn2:
        if st.button("📊 Export", use_container_width=True, key="export_btn"):
            st.success("Export started!")
    
    st.markdown("---")
    
    # Model selection with icon
    st.markdown("### 🤖 Model Settings")
    selected_model = st.selectbox(
        "Active Model",
        ["🤖 Random Forest", "⚡ XGBoost", "🧠 Neural Network", "🎯 Ensemble"],
        index=0
    )
    
    # Threshold with better styling
    drift_threshold = st.slider("🎯 Drift Threshold", 0.0, 1.0, 0.15, 0.01)
    
    st.markdown("---")
    
    # Action buttons group
    st.markdown("### ⚡ Actions")
    
    if st.button("🚀 Train New Model", use_container_width=True):
        with st.spinner("Training model..."):
            time.sleep(2)
        st.success("Model trained successfully!")
    
    if st.button("📈 View Reports", use_container_width=True):
        st.info("Opening reports dashboard...")
    
    if st.button("⚙️ Advanced Settings", use_container_width=True):
        st.warning("Advanced settings panel")
    
    st.markdown("---")
    
    # Danger zone
    with st.expander("⚠️ Danger Zone"):
        if st.button("🗑️ Reset All Data", use_container_width=True):
            st.error("Are you sure? This action cannot be undone!")
        if st.button("🔄 Retrain from Scratch", use_container_width=True):
            st.warning("This will retrain all models")

# =========================
# MAIN CONTENT WITH ENHANCED BUTTONS
# =========================
# Action bar with various buttons
st.markdown("### 📊 Control Center")
col_action1, col_action2, col_action3, col_action4, col_action5 = st.columns(5)

with col_action1:
    if st.button("📊 Dashboard", use_container_width=True):
        st.toast("Dashboard view activated!")

with col_action2:
    if st.button("📈 Analytics", use_container_width=True):
        st.toast("Analytics view activated!")

with col_action3:
    if st.button("🔍 Monitor", use_container_width=True):
        st.toast("Monitoring started!")

with col_action4:
    if st.button("📝 Reports", use_container_width=True):
        st.toast("Generating reports...")

with col_action5:
    if st.button("⚙️ Settings", use_container_width=True):
        st.toast("Settings panel opened!")

st.markdown("---")

# =========================
# API DATA FETCHING
# =========================
@st.cache_data(ttl=5)
def fetch_api_data():
    try:
        response = requests.get("http://127.0.0.1:8000/", timeout=2)
        if response.status_code == 200:
            return response.json()
    except:
        pass
    return None

# Auto-refresh checkbox with custom styling
col_refresh1, col_refresh2 = st.columns([3, 1])
with col_refresh2:
    auto_refresh = st.checkbox("🔄 Auto-refresh (5s)", value=False)

if auto_refresh:
    api_data = fetch_api_data()
    if api_data:
        st.success("✅ API connected - Live data streaming")
    else:
        st.warning("⚠️ API not connected - Showing simulated data")
else:
    api_data = None
    if st.button("🔄 Fetch Latest Data", use_container_width=False):
        api_data = fetch_api_data()
        if api_data:
            st.success("✅ Data fetched successfully!")

# =========================
# TOP KPI CARDS
# =========================
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown("""
    <div class="kpi-card">
        <div style="font-size: 0.85rem; color: #a5b4fc;">🎯 MODEL ACCURACY</div>
        <div class="metric-value">94.3%</div>
        <div style="font-size: 0.75rem; color: #10b981;">↑ +2.1% vs baseline</div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="kpi-card">
        <div style="font-size: 0.85rem; color: #a5b4fc;">⚡ INFERENCE LATENCY</div>
        <div class="metric-value">28 ms</div>
        <div style="font-size: 0.75rem; color: #10b981;">↓ -7ms improvement</div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="kpi-card">
        <div style="font-size: 0.85rem; color: #a5b4fc;">⚠️ DRIFT ALERTS</div>
        <div class="metric-value">3</div>
        <div style="font-size: 0.75rem; color: #f59e0b;">⚠️ Moderate drift detected</div>
    </div>
    """, unsafe_allow_html=True)

with col4:
    st.markdown("""
    <div class="kpi-card">
        <div style="font-size: 0.85rem; color: #a5b4fc;">📊 TOTAL PREDICTIONS</div>
        <div class="metric-value">12.4K</div>
        <div style="font-size: 0.75rem; color: #6b7280;">Last 24 hours</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")

# =========================
# CHARTS SECTION
# =========================
def generate_time_series():
    time_points = pd.date_range(start='2024-01-01', periods=50, freq='H')
    accuracy = 70 + np.cumsum(np.random.normal(0.2, 0.5, 50))
    accuracy = np.clip(accuracy, 60, 98)
    latency = 25 + np.abs(np.random.normal(0, 3, 50))
    return time_points, accuracy, latency

time_points, accuracy_series, latency_series = generate_time_series()

fig = make_subplots(
    rows=2, cols=2,
    subplot_titles=('📊 Model Accuracy Over Time', '⚡ Inference Latency Trend',
                    '📈 Feature Importance', '🔄 Data Drift Detection'),
    specs=[[{"type": "scatter"}, {"type": "scatter"}],
           [{"type": "bar"}, {"type": "scatter"}]],
    vertical_spacing=0.12,
    horizontal_spacing=0.1
)

fig.add_trace(
    go.Scatter(x=time_points, y=accuracy_series, mode='lines+markers',
               name='Accuracy', line=dict(color='#4f46e5', width=2),
               marker=dict(size=6, color='#7c3aed')),
    row=1, col=1
)

fig.add_trace(
    go.Scatter(x=time_points, y=latency_series, mode='lines',
               name='Latency', line=dict(color='#10b981', width=2),
               fill='tozeroy', fillcolor='rgba(16,185,129,0.1)'),
    row=1, col=2
)

features = ['Feature A', 'Feature B', 'Feature C', 'Feature D', 'Feature E']
importance = [0.35, 0.25, 0.18, 0.12, 0.10]
fig.add_trace(
    go.Bar(x=importance, y=features, orientation='h',
           marker=dict(color=px.colors.sequential.Viridis, 
                       line=dict(color='rgba(255,255,255,0.2)', width=1))),
    row=2, col=1
)

drift_scores = np.random.uniform(0, 0.3, 50)
drift_scores[-10:] += np.random.uniform(0.05, 0.15, 10)
fig.add_trace(
    go.Scatter(x=time_points, y=drift_scores, mode='lines',
               name='Drift Score', line=dict(color='#ef4444', width=2),
               fill='tozeroy', fillcolor='rgba(239,68,68,0.1)'),
    row=2, col=2
)

fig.add_hline(y=drift_threshold, line_dash="dash", line_color="#f59e0b",
              annotation_text="Threshold", row=2, col=2)

fig.update_layout(
    height=800,
    showlegend=False,
    template='plotly_dark',
    paper_bgcolor='rgba(0,0,0,0)',
    plot_bgcolor='rgba(0,0,0,0)',
    font=dict(family='Inter, sans-serif', size=12),
    title_font_size=14,
    hovermode='closest'
)

fig.update_xaxes(showgrid=True, gridwidth=0.5, gridcolor='rgba(255,255,255,0.05)')
fig.update_yaxes(showgrid=True, gridwidth=0.5, gridcolor='rgba(255,255,255,0.05)')

st.plotly_chart(fig, use_container_width=True)

# =========================
# ACTION BUTTONS BELOW CHARTS
# =========================
st.markdown("---")
st.markdown("### 🛠️ Quick Actions")

col_btn_a, col_btn_b, col_btn_c, col_btn_d = st.columns(4)

with col_btn_a:
    if st.button("📊 Generate Report", use_container_width=True):
        st.balloons()
        st.success("Report generated successfully!")

with col_btn_b:
    if st.button("🔍 Run Diagnostics", use_container_width=True):
        with st.spinner("Running diagnostics..."):
            time.sleep(1.5)
        st.info("Diagnostics completed - No issues found")

with col_btn_c:
    if st.button("💾 Save Session", use_container_width=True):
        st.toast("Session saved!", icon="💾")

with col_btn_d:
    if st.button("📤 Share Dashboard", use_container_width=True):
        st.code("https://automl-dashboard.com/share/abc123", language=None)

st.markdown("---")

# =========================
# BOTTOM SECTION - API DATA
# =========================
st.markdown("### 📡 Real-time API Feed")

if api_data:
    st.json(api_data)
    col_download1, col_download2 = st.columns(2)
    with col_download1:
        if st.button("📥 Download API Data", use_container_width=True):
            st.success("Data downloaded!")
    with col_download2:
        if st.button("🔄 Refresh Feed", use_container_width=True):
            st.rerun()
else:
    st.info("📡 Waiting for API connection... (Run FastAPI backend at http://127.0.0.1:8000)")

# Footer with action buttons
st.markdown("---")
footer_col1, footer_col2, footer_col3, footer_col4 = st.columns(4)

with footer_col1:
    st.caption("🔒 Enterprise Security Enabled")
with footer_col2:
    st.caption("📊 AutoML Version 3.2.0")
with footer_col3:
    st.caption("🎯 Real-time Monitoring Active")
with footer_col4:
    if st.button("ℹ️ About", use_container_width=True):
        st.info("AutoML Dashboard Pro - Enterprise Edition")

# Floating action button (FAB)
st.markdown("""
<div class="fab" data-tooltip="Quick Actions">
    <span style="color: white; font-size: 24px;">+</span>
</div>
""", unsafe_allow_html=True)

# Auto-refresh rerun
if auto_refresh:
    time.sleep(5)
    st.rerun()