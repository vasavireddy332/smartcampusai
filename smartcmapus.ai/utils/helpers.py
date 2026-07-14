import streamlit as st
import html
from pathlib import Path
from config.config import Config

def sanitize_input(text: str) -> str:
    """Sanitizes text to prevent basic XSS or HTML injection in custom components."""
    if not text:
        return ""
    return html.escape(text.strip())

def inject_custom_css():
    """Injects custom CSS from assets/styles.css to apply glassmorphism styling."""
    css_path = Config.ASSETS_DIR / "styles.css"
    if css_path.exists():
        try:
            with open(css_path, "r", encoding="utf-8") as f:
                css_content = f.read()
            st.markdown(f"<style>{css_content}</style>", unsafe_allow_html=True)
        except IOError:
            pass
    else:
        # Fallback basic styles if the CSS file doesn't load
        fallback_css = """
        <style>
        .stApp {
            background-color: #0b0c10;
            color: #f8f9fa;
        }
        </style>
        """
        st.markdown(fallback_css, unsafe_allow_html=True)

def render_glass_card(title: str, content: str, icon: str = "") -> str:
    """Returns raw HTML for a futuristic glassmorphic card."""
    icon_html = f"<div class='card-icon'>{icon}</div>" if icon else ""
    return f"""
    <div class="glass-card">
        {icon_html}
        <h3 class="card-title">{sanitize_input(title)}</h3>
        <p class="card-body">{sanitize_input(content)}</p>
    </div>
    """

def render_metric_card(label: str, value: str, subtext: str = "", trend: str = "") -> str:
    """Returns HTML for a glassmorphic metric card with trend indicators."""
    trend_class = ""
    trend_arrow = ""
    if trend == "up":
        trend_class = "trend-up"
        trend_arrow = "▲"
    elif trend == "down":
        trend_class = "trend-down"
        trend_arrow = "▼"
        
    trend_html = f"<span class='metric-trend {trend_class}'>{trend_arrow} {subtext}</span>" if subtext else ""
    
    return f"""
    <div class="metric-card">
        <div class="metric-label">{sanitize_input(label)}</div>
        <div class="metric-value">{sanitize_input(value)}</div>
        {trend_html}
    </div>
    """

def check_auth_redirect():
    """Ensures user is logged in, otherwise redirects to the login screen."""
    if "user" not in st.session_state or st.session_state.user is None:
        st.warning("⚠️ Access Denied. Please log in first.")
        st.switch_page("pages/Login.py")
        st.stop()
