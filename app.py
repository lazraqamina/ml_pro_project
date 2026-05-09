"""
╔═══════════════════════════════════════════════════════════════════════════════╗
║                    AUTOML ENTERPRISE DASHBOARD 5.0                            ║
║                  Next-Generation AI Intelligence Platform                     ║
╚═══════════════════════════════════════════════════════════════════════════════╝
"""

import streamlit as st
import requests
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
import time
import json
from typing import Optional, Dict, Any, Tuple
from dataclasses import dataclass
from enum import Enum

# ============================================================================
# CONFIGURATION & CONSTANTS
# ============================================================================

class Theme(Enum):
    DARK = "dark"
    DARKER = "darker"
    MIDNIGHT = "midnight"

class ChartType(Enum):
    LINE = "line"
    BAR = "bar"
    AREA = "area"
    SCATTER = "scatter"

@dataclass
class DashboardConfig:
    """Dashboard configuration settings"""
    title: str = "AutoML Enterprise Dashboard"
    version: str = "5.0.0"
    theme: Theme = Theme.MIDNIGHT
    auto_refresh: bool = False
    refresh_interval: int = 10
    api_url: str = "http://127.0.0.1:8000"
    page_icon: str = "🎯"
    layout: str = "wide"
    
config = DashboardConfig()

# ============================================================================
# SESSION STATE INITIALIZATION
# ============================================================================
if 'auto_refresh' not in st.session_state:
    st.session_state.auto_refresh = False
if 'refresh_seconds' not in st.session_state:
    st.session_state.refresh_seconds = 5
if 'drift_threshold' not in st.session_state:
    st.session_state.drift_threshold = 0.12
if 'selected_model' not in st.session_state:
    st.session_state.selected_model = "🎯 Neural Ensemble"

# ============================================================================
# PAGE CONFIGURATION
# ============================================================================
st.set_page_config(
    page_title=f"{config.title} v{config.version}",
    page_icon=config.page_icon,
    layout=config.layout,
    initial_sidebar_state="expanded",
    menu_items={
        'Get Help': 'https://docs.automl.com',
        'Report a bug': "https://github.com/automl/issues",
        'About': f"# {config.title}\nVersion {config.version}\nEnterprise Edition"
    }
)

# ============================================================================
# ADVANCED 3D CSS WITH HOLOGRAPHIC EFFECTS
# ============================================================================
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@300;400;500;600;700;800&family=Space+Grotesk:wght@300;400;500;600;700&display=swap');
    
    :root {
        --primary: #4f46e5;
        --primary-dark: #4338ca;
        --primary-light: #818cf8;
        --secondary: #7c3aed;
        --accent: #ec4899;
        --success: #10b981;
        --warning: #f59e0b;
        --error: #ef4444;
        --dark-bg: #0a0c10;
        --card-bg: #1a1e2e;
        --border: rgba(255,255,255,0.08);
        --glow: rgba(79,70,229,0.4);
    }
    
    @keyframes holographicShift {
        0% { background-position: 0% 50%; filter: hue-rotate(0deg); }
        50% { background-position: 100% 50%; filter: hue-rotate(10deg); }
        100% { background-position: 0% 50%; filter: hue-rotate(0deg); }
    }
    
    @keyframes float3d {
        0% { transform: translateY(0px) rotateX(0deg); }
        50% { transform: translateY(-10px) rotateX(5deg); }
        100% { transform: translateY(0px) rotateX(0deg); }
    }
    
    @keyframes pulseGlow {
        0%, 100% { box-shadow: 0 0 20px rgba(79,70,229,0.3); }
        50% { box-shadow: 0 0 40px rgba(79,70,229,0.6); }
    }
    
    @keyframes spinSlow {
        from { transform: rotate(0deg); }
        to { transform: rotate(360deg); }
    }
    
    .stApp {
        background: radial-gradient(ellipse at 20% 30%, rgba(15, 25, 45, 0.98), rgba(5, 10, 25, 0.99));
        font-family: 'Plus Jakarta Sans', sans-serif;
    }
    
    .holographic-card {
        background: linear-gradient(135deg, rgba(30, 35, 55, 0.9), rgba(20, 25, 45, 0.95));
        backdrop-filter: blur(12px);
        border-radius: 24px;
        padding: 1.5rem;
        border: 1px solid rgba(255,255,255,0.1);
        position: relative;
        overflow: hidden;
        transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
        box-shadow: 0 20px 40px rgba(0,0,0,0.3);
        margin-bottom: 1rem;
    }
    
    .holographic-card::before {
        content: '';
        position: absolute;
        top: 0;
        left: -100%;
        width: 100%;
        height: 100%;
        background: linear-gradient(90deg, transparent, rgba(255,255,255,0.1), transparent);
        transition: left 0.6s;
    }
    
    .holographic-card:hover::before {
        left: 100%;
    }
    
    .holographic-card:hover {
        transform: translateY(-8px) scale(1.01);
        border-color: rgba(79,70,229,0.5);
        box-shadow: 0 30px 50px rgba(0,0,0,0.4);
    }
    
    .kpi-tile-3d {
        background: linear-gradient(145deg, #1a1f30, #111520);
        border-radius: 20px;
        padding: 1.25rem;
        position: relative;
        overflow: hidden;
        transition: all 0.3s ease;
        border: 1px solid rgba(255,255,255,0.05);
        box-shadow: 0 10px 25px rgba(0,0,0,0.2);
        margin-bottom: 1rem;
    }
    
    .kpi-tile-3d::after {
        content: '';
        position: absolute;
        top: -50%;
        right: -50%;
        width: 150%;
        height: 150%;
        background: radial-gradient(circle, rgba(79,70,229,0.1), transparent);
        opacity: 0;
        transition: opacity 0.3s;
    }
    
    .kpi-tile-3d:hover::after {
        opacity: 1;
    }
    
    .kpi-tile-3d:hover {
        transform: translateY(-5px);
        box-shadow: 0 15px 35px rgba(79,70,229,0.2);
    }
    
    .kpi-label {
        font-size: 0.7rem;
        text-transform: uppercase;
        letter-spacing: 0.12em;
        color: #a5b4fc;
        font-weight: 600;
    }
    
    .kpi-value {
        font-size: 2.2rem;
        font-weight: 800;
        background: linear-gradient(135deg, #ffffff, #a5b4fc, #c084fc);
        background-size: 200% auto;
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin: 0.5rem 0;
        animation: holographicShift 3s ease infinite;
    }
    
    .btn-premium {
        background: linear-gradient(135deg, #4f46e5, #7c3aed, #ec4899);
        background-size: 200% auto;
        border: none;
        color: white;
        padding: 12px 24px;
        border-radius: 14px;
        font-weight: 600;
        cursor: pointer;
        transition: all 0.3s ease;
        box-shadow: 0 5px 20px rgba(79,70,229,0.4);
        width: 100%;
        font-size: 0.9rem;
    }
    
    .btn-premium:hover {
        transform: translateY(-3px);
        box-shadow: 0 10px 30px rgba(79,70,229,0.6);
        background-position: right center;
    }
    
    .css-1d391kg {
        background: linear-gradient(180deg, rgba(10, 15, 30, 0.98), rgba(5, 10, 20, 0.99)) !important;
        backdrop-filter: blur(20px);
        border-right: 1px solid rgba(255,255,255,0.05);
    }
    
    .progress-3d {
        background: rgba(255,255,255,0.08);
        border-radius: 12px;
        overflow: hidden;
        height: 6px;
        margin-top: 12px;
    }
    
    .progress-fill {
        background: linear-gradient(90deg, #4f46e5, #7c3aed, #ec4899);
        height: 100%;
        border-radius: 12px;
        animation: holographicShift 2s ease infinite;
    }
    
    .badge-enterprise {
        background: linear-gradient(135deg, rgba(79,70,229,0.2), rgba(124,58,237,0.1));
        border: 1px solid rgba(79,70,229,0.4);
        border-radius: 20px;
        padding: 4px 12px;
        font-size: 0.7rem;
        font-weight: 600;
        color: #a5b4fc;
    }
    
    .badge-live {
        background: linear-gradient(135deg, rgba(16,185,129,0.2), rgba(5,150,105,0.1));
        border: 1px solid rgba(16,185,129,0.4);
        color: #10b981;
    }
    
    .status-3d {
        display: inline-flex;
        align-items: center;
        gap: 8px;
        background: rgba(16,185,129,0.1);
        border-radius: 20px;
        padding: 4px 12px;
        font-size: 0.7rem;
        font-weight: 600;
        color: #10b981;
    }
    
    .status-dot {
        width: 8px;
        height: 8px;
        background: #10b981;
        border-radius: 50%;
        animation: pulseGlow 2s infinite;
    }
    
    ::-webkit-scrollbar {
        width: 6px;
        height: 6px;
    }
    
    ::-webkit-scrollbar-track {
        background: #111520;
        border-radius: 10px;
    }
    
    ::-webkit-scrollbar-thumb {
        background: linear-gradient(135deg, #4f46e5, #7c3aed);
        border-radius: 10px;
    }
    
    .stButton > button {
        background: linear-gradient(135deg, #4f46e5, #7c3aed);
        color: white;
        border: none;
        border-radius: 12px;
        font-weight: 600;
        transition: all 0.3s ease;
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 5px 15px rgba(79,70,229,0.4);
    }
    
    .stMetric {
        background: rgba(30, 35, 55, 0.5);
        border-radius: 12px;
        padding: 10px;
    }
    
    .stMetric label {
        color: #a5b4fc !important;
    }
</style>
""", unsafe_allow_html=True)

# ============================================================================
# CUSTOM 3D LOGO COMPONENT
# ============================================================================
def render_3d_logo(size: int = 50, animated: bool = True) -> str:
    """Render animated 3D logo SVG"""
    animation = "animation: spinSlow 10s linear infinite;" if animated else ""
    return f"""
    <svg width="{size}" height="{size}" viewBox="0 0 50 50" fill="none" xmlns="http://www.w3.org/2000/svg" style="{animation}">
        <defs>
            <linearGradient id="logoGrad" x1="0%" y1="0%" x2="100%" y2="100%">
                <stop offset="0%" stop-color="#4f46e5"/>
                <stop offset="50%" stop-color="#7c3aed"/>
                <stop offset="100%" stop-color="#ec4899"/>
            </linearGradient>
            <filter id="glowFilter">
                <feGaussianBlur stdDeviation="3" result="blur"/>
                <feMerge>
                    <feMergeNode in="blur"/>
                    <feMergeNode in="SourceGraphic"/>
                </feMerge>
            </filter>
        </defs>
        <rect width="50" height="50" rx="12" fill="url(#logoGrad)" filter="url(#glowFilter)"/>
        <path d="M15 25L25 15L35 25L25 35L15 25Z" stroke="white" stroke-width="2.5" fill="none" stroke-linecap="round"/>
        <circle cx="25" cy="25" r="4" fill="white"/>
        <line x1="25" y1="15" x2="25" y2="8" stroke="white" stroke-width="2.5" stroke-linecap="round"/>
        <line x1="25" y1="42" x2="25" y2="35" stroke="white" stroke-width="2.5" stroke-linecap="round"/>
        <line x1="15" y1="25" x2="8" y2="25" stroke="white" stroke-width="2.5" stroke-linecap="round"/>
        <line x1="42" y1="25" x2="35" y2="25" stroke="white" stroke-width="2.5" stroke-linecap="round"/>
    </svg>
    """

def render_header():
    """Render premium header with 3D logo"""
    col1, col2, col3 = st.columns([1, 6, 3])
    
    with col1:
        st.markdown(f"""
        <div style="display: inline-block; animation: float3d 3s ease-in-out infinite;">
            {render_3d_logo(55, True)}
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div>
            <h1 style="margin: 0; font-size: 1.8rem; font-weight: 800;
                       background: linear-gradient(135deg, #ffffff, #a5b4fc, #c084fc, #ec4899);
                       background-size: 300% auto;
                       -webkit-background-clip: text;
                       -webkit-text-fill-color: transparent;
                       animation: holographicShift 4s ease infinite;">
                AutoML Enterprise Intelligence
            </h1>
            <p style="margin: 0; color: #a5b4fc; font-size: 0.8rem;">
                Next-Generation AI Platform • Real-time Analytics • Predictive Intelligence
            </p>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div style="display: flex; gap: 12px; justify-content: flex-end; align-items: center;">
            <div class="status-3d">
                <div class="status-dot"></div>
                SYSTEM ONLINE
            </div>
            <span class="badge-enterprise">ENTERPRISE</span>
            <span class="badge-enterprise badge-live">LIVE</span>
            <span class="badge-enterprise">v5.0</span>
        </div>
        """, unsafe_allow_html=True)

# ============================================================================
# SIDEBAR COMPONENT
# ============================================================================
def render_sidebar():
    """Render premium sidebar with 3D effects"""
    with st.sidebar:
        st.markdown(f"""
        <div style="text-align: center; padding: 1rem 0;">
            <div style="display: inline-block; animation: float3d 3s ease-in-out infinite;">
                {render_3d_logo(45, True)}
            </div>
            <h3 style="margin-top: 0.75rem; margin-bottom: 0.25rem;">AutoML Pro</h3>
            <p style="color: #6b7280; font-size: 0.7rem;">Enterprise Edition</p>
            <div class="status-3d" style="justify-content: center;">
                <div class="status-dot"></div>
                CONNECTED
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("---")
        
        # Control Panel Section
        st.markdown("### 🎛️ Control Center")
        
        # Auto-refresh with premium toggle
        st.session_state.auto_refresh = st.toggle(
            "🔄 Live Mode", 
            value=st.session_state.auto_refresh, 
            help="Enable real-time auto-refresh"
        )
        
        if st.session_state.auto_refresh:
            refresh_int = st.select_slider(
                "Update Frequency",
                options=["2s", "5s", "10s", "30s"],
                value="5s"
            )
            st.session_state.refresh_seconds = int(refresh_int.replace("s", ""))
        
        st.markdown("---")
        
        # Model Configuration
        st.markdown("### 🤖 Model Hub")
        st.session_state.selected_model = st.selectbox(
            "Active Intelligence",
            ["🎯 Neural Ensemble", "⚡ XGBoost Ultra", "🧠 Deep Learning", "🎭 Quantum ML"],
            index=0,
            help="Select the active model for predictions"
        )
        
        st.session_state.drift_threshold = st.slider(
            "🎯 Drift Sensitivity",
            min_value=0.0,
            max_value=0.5,
            value=st.session_state.drift_threshold,
            step=0.01,
            help="Concept drift detection threshold"
        )
        
        st.markdown("---")
        
        # Quick Actions
        st.markdown("### ⚡ Quick Commands")
        
        col1, col2 = st.columns(2)
        with col1:
            if st.button("🔄 Sync", use_container_width=True):
                st.toast("Synchronizing data...", icon="🔄")
                time.sleep(0.5)
                st.rerun()
        with col2:
            if st.button("📊 Export", use_container_width=True):
                st.balloons()
                st.success("Report generated!")
        
        if st.button("🚀 Deploy Model", use_container_width=True):
            with st.spinner("Deploying to production..."):
                time.sleep(1.5)
            st.success("Deployment successful!")
            st.balloons()
        
        st.markdown("---")
        
        # System Health
        st.markdown("### 💻 System Health")
        
        health_col1, health_col2 = st.columns(2)
        with health_col1:
            st.metric("CPU", "28%", "↓ 6%")
            st.metric("GPU", "72%", "↑ 5%")
        with health_col2:
            st.metric("RAM", "3.8GB", "↑ 4%")
            st.metric("Disk", "156GB", "↓ 2%")
        
        st.markdown("---")
        st.caption("© 2024 AutoML Enterprise | All Rights Reserved")

# ============================================================================
# KPI TILES COMPONENT
# ============================================================================
def render_kpi_tiles():
    """Render premium KPI tiles with animations"""
    st.markdown("### 📊 Performance Metrics")
    
    cols = st.columns(4)
    
    kpis = [
        {"label": "MODEL ACCURACY", "value": "97.2%", "trend": "+2.8%", "trend_up": True, "progress": 97},
        {"label": "INFERENCE LATENCY", "value": "18ms", "trend": "-7ms", "trend_up": False, "progress": 82},
        {"label": "DRIFT ALERTS", "value": "1", "trend": "-2", "trend_up": False, "progress": 8},
        {"label": "TOTAL PREDICTIONS", "value": "189K", "trend": "+24.5%", "trend_up": True, "progress": 85}
    ]
    
    for idx, (col, kpi) in enumerate(zip(cols, kpis)):
        with col:
            trend_color = "#10b981" if kpi["trend_up"] else "#f59e0b"
            trend_icon = "↑" if kpi["trend_up"] else "↓"
            
            st.markdown(f"""
            <div class="kpi-tile-3d" style="animation-delay: {idx * 0.1}s;">
                <div class="kpi-label">{kpi['label']}</div>
                <div class="kpi-value">{kpi['value']}</div>
                <div style="display: flex; justify-content: space-between; margin-bottom: 0.5rem;">
                    <span style="color: {trend_color}; font-size: 0.7rem;">{trend_icon} {kpi['trend']}</span>
                    <span style="color: #6b7280; font-size: 0.7rem;">vs baseline</span>
                </div>
                <div class="progress-3d">
                    <div class="progress-fill" style="width: {kpi['progress']}%;"></div>
                </div>
            </div>
            """, unsafe_allow_html=True)

# ============================================================================
# CHART GENERATORS
# ============================================================================
def generate_3d_surface_chart() -> go.Figure:
    """Generate 3D surface chart for model performance"""
    x = np.linspace(-3, 3, 50)
    y = np.linspace(-3, 3, 50)
    X, Y = np.meshgrid(x, y)
    Z = np.sin(np.sqrt(X**2 + Y**2)) * np.exp(-0.1 * (X**2 + Y**2))
    
    fig = go.Figure(data=[go.Surface(
        x=X, y=Y, z=Z,
        colorscale='Viridis',
        opacity=0.95,
        showscale=True,
        colorbar=dict(title="Performance", x=1.02)
    )])
    
    fig.update_layout(
        title=dict(text="<b>3D Model Performance Surface</b>", x=0.5, font=dict(size=16)),
        scene=dict(
            xaxis_title="Feature Space X",
            yaxis_title="Feature Space Y",
            zaxis_title="Accuracy Score",
            camera=dict(eye=dict(x=1.8, y=1.8, z=1.5)),
            bgcolor='rgba(0,0,0,0)'
        ),
        template='plotly_dark',
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        height=500,
        margin=dict(l=0, r=0, t=50, b=0)
    )
    
    return fig

def generate_time_series_chart() -> go.Figure:
    """Generate time series chart for accuracy"""
    np.random.seed(42)
    dates = pd.date_range(start='2024-01-01', periods=60, freq='h')
    accuracy = 85 + np.cumsum(np.random.normal(0.05, 0.3, 60))
    accuracy = np.clip(accuracy, 82, 98)
    
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=dates, y=accuracy,
        mode='lines+markers',
        name='Accuracy',
        line=dict(color='#4f46e5', width=3),
        marker=dict(size=6, color='#7c3aed', symbol='circle'),
        fill='tozeroy',
        fillcolor='rgba(79,70,229,0.15)'
    ))
    
    fig.update_layout(
        title="<b>Model Accuracy Evolution</b>",
        template='plotly_dark',
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        height=400,
        xaxis_title="Timestamp",
        yaxis_title="Accuracy (%)"
    )
    
    return fig

def generate_feature_importance() -> go.Figure:
    """Generate feature importance chart"""
    features = ['Feature_5', 'Feature_4', 'Feature_3', 'Feature_2', 'Feature_1']
    importance = [0.08, 0.12, 0.18, 0.27, 0.35]
    
    fig = go.Figure(data=[go.Bar(
        x=features, y=importance,
        marker=dict(color=importance, colorscale='Viridis', showscale=True),
        text=[f'{i*100:.1f}%' for i in importance],
        textposition='outside'
    )])
    
    fig.update_layout(
        title="<b>Feature Importance Analysis</b>",
        template='plotly_dark',
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        height=400,
        xaxis_title="Features",
        yaxis_title="Importance Score"
    )
    
    return fig

def generate_drift_chart(threshold: float = 0.12) -> go.Figure:
    """Generate drift detection chart"""
    steps = list(range(1, 61))
    drift_scores = np.random.uniform(0.02, 0.18, 60)
    drift_scores[-15:] += np.random.uniform(0.03, 0.08, 15)
    drift_scores = np.clip(drift_scores, 0.01, 0.35)
    
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=steps, y=drift_scores,
        mode='lines',
        name='Drift Score',
        line=dict(color='#ef4444', width=2.5),
        fill='tozeroy',
        fillcolor='rgba(239,68,68,0.15)'
    ))
    
    fig.add_hline(
        y=threshold,
        line_dash="dash",
        line_color="#f59e0b",
        annotation_text=f"Threshold: {threshold}",
        annotation_position="top right"
    )
    
    fig.update_layout(
        title="<b>Concept Drift Monitor</b>",
        template='plotly_dark',
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        height=400,
        xaxis_title="Time Steps",
        yaxis_title="Drift Score"
    )
    
    return fig

# ============================================================================
# MAIN DASHBOARD RENDER
# ============================================================================
def render_main_content():
    """Render main dashboard content"""
    
    # Header
    render_header()
    st.markdown("---")
    
    # KPI Tiles
    render_kpi_tiles()
    st.markdown("---")
    
    # Advanced Charts Section
    st.markdown("### 🌟 Advanced Analytics")
    
    # 3D Surface Chart
    with st.container():
        st.markdown('<div class="holographic-card">', unsafe_allow_html=True)
        fig_3d = generate_3d_surface_chart()
        st.plotly_chart(fig_3d, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Two Column Charts
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown('<div class="holographic-card">', unsafe_allow_html=True)
        fig_ts = generate_time_series_chart()
        st.plotly_chart(fig_ts, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col2:
        st.markdown('<div class="holographic-card">', unsafe_allow_html=True)
        fig_imp = generate_feature_importance()
        st.plotly_chart(fig_imp, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Drift Detection
    st.markdown('<div class="holographic-card">', unsafe_allow_html=True)
    fig_drift = generate_drift_chart(st.session_state.drift_threshold)
    st.plotly_chart(fig_drift, use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Metrics Table
    st.markdown("---")
    st.markdown("### 📈 Detailed Metrics")
    
    col_metrics1, col_metrics2, col_metrics3 = st.columns(3)
    
    with col_metrics1:
        st.markdown('<div class="holographic-card">', unsafe_allow_html=True)
        st.markdown("#### 🎯 Classification Report")
        metrics_df = pd.DataFrame({
            'Metric': ['Precision', 'Recall', 'F1-Score', 'AUC-ROC'],
            'Value': ['95.2%', '93.8%', '94.5%', '97.3%'],
            'Trend': ['↑ 2.1%', '↑ 1.9%', '↑ 2.0%', '↑ 2.8%']
        })
        st.dataframe(metrics_df, use_container_width=True, hide_index=True)
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col_metrics2:
        st.markdown('<div class="holographic-card">', unsafe_allow_html=True)
        st.markdown("#### 🔍 Recent Predictions")
        live_data = pd.DataFrame({
            'Time': [(datetime.now() - timedelta(seconds=i*5)).strftime('%H:%M:%S') for i in range(5)],
            'Prediction': ['Class A ✓', 'Class B ✓', 'Class A ✓', 'Class C ⚠', 'Class B ✓'],
            'Confidence': ['98%', '95%', '97%', '89%', '96%']
        })
        st.dataframe(live_data, use_container_width=True, hide_index=True)
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col_metrics3:
        st.markdown('<div class="holographic-card">', unsafe_allow_html=True)
        st.markdown("#### ⚡ Real-time Metrics")
        
        st.metric("Predictions/sec", "1,247", delta="+156")
        st.metric("Avg Confidence", "94.8%", delta="+2.3%")
        st.metric("Cache Hit Rate", "99.2%", delta="+0.5%")
        st.markdown('</div>', unsafe_allow_html=True)

# ============================================================================
# ACTION BUTTONS PANEL
# ============================================================================
def render_action_panel():
    """Render premium action buttons panel"""
    st.markdown("---")
    st.markdown("### 🚀 Intelligence Actions")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        if st.button("📊 Generate Report", use_container_width=True):
            with st.spinner("Generating report..."):
                time.sleep(1)
            st.success("Report generated!")
            st.balloons()
    
    with col2:
        if st.button("🔄 Retrain Models", use_container_width=True):
            with st.spinner("Retraining models..."):
                time.sleep(1.5)
            st.success("Retraining initiated!")
    
    with col3:
        if st.button("📈 Export Analytics", use_container_width=True):
            with st.spinner("Exporting data..."):
                time.sleep(1)
            st.success("Export completed!")
    
    with col4:
        if st.button("⚡ Optimize Pipeline", use_container_width=True):
            with st.spinner("Optimizing pipeline..."):
                time.sleep(1.5)
            st.success("Optimization started!")

# ============================================================================
# FOOTER COMPONENT
# ============================================================================
def render_footer():
    """Render premium footer"""
    st.markdown("---")
    
    col1, col2, col3, col4, col5 = st.columns(5)
    
    with col1:
        st.caption("🔒 Enterprise Security")
    with col2:
        st.caption("🚀 99.99% Uptime")
    with col3:
        st.caption("📊 AutoML v5.0")
    with col4:
        st.caption("🎯 Real-time AI")
    with col5:
        st.caption(f"🕐 {datetime.now().strftime('%H:%M:%S')}")

# ============================================================================
# API INTEGRATION
# ============================================================================
def check_api_connection() -> bool:
    """Check API connection status"""
    try:
        response = requests.get(f"{config.api_url}/health", timeout=2)
        return response.status_code == 200
    except:
        return False

def render_api_status():
    """Render API connection status component"""
    st.markdown("---")
    st.markdown("### 📡 Data Pipeline Status")
    
    if check_api_connection():
        st.success("✅ Connected to AutoML Intelligence Engine")
        st.info("📊 Streaming live predictions in real-time")
    else:
        st.warning("⚠️ Awaiting API Connection")
        with st.expander("🔧 Connection Guide"):
            st.code("""
            # Start the FastAPI backend:
            cd ml_pro_project
            python automl_api.py
            
            # Verify API is running:
            curl http://127.0.0.1:8000/health
            
            # Then refresh this dashboard
            """, language="bash")

# ============================================================================
# MAIN EXECUTION
# ============================================================================
def main():
    """Main dashboard entry point"""
    
    # Render sidebar
    render_sidebar()
    
    # Render main content
    render_main_content()
    
    # Render action panel
    render_action_panel()
    
    # Render API status
    render_api_status()
    
    # Render footer
    render_footer()
    
    # Auto-refresh logic
    if st.session_state.auto_refresh:
        time.sleep(st.session_state.refresh_seconds)
        st.rerun()

if __name__ == "__main__":
    main()