import streamlit as st
from PIL import Image
import base64
from pathlib import Path
from utils.helpers import inject_custom_css
from config.config import Config

# Must be the very first Streamlit command
st.set_page_config(
    page_title="Smart Campus AI",
    page_icon="assets/logo.png" if Path("assets/logo.png").exists() else "🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Initialize Session State
if "user" not in st.session_state:
    st.session_state.user = None

# Inject custom futuristic stylesheet
inject_custom_css()

def get_image_base64(path: str) -> str:
    """Encodes an image to base64 for embedding in raw HTML."""
    try:
        with open(path, "rb") as image_file:
            return base64.b64encode(image_file.read()).decode()
    except Exception:
        return ""

# Configure routing and navigation flow
if st.session_state.user is None:
    # Public facing views
    pages = [
        st.Page("pages/Login.py", title="Login", icon="🔑", default=True),
        st.Page("pages/Register.py", title="Register", icon="📝")
    ]
    
    pg = st.navigation(pages)
    pg.run()
else:
    # Logged-in / Protected views
    pages = [
        st.Page("pages/Dashboard.py", title="Dashboard", icon="📊", default=True),
        st.Page("pages/AI_Assistant.py", title="AI Assistant", icon="💬"),
        st.Page("pages/Attendance.py", title="Attendance", icon="📅"),
        st.Page("pages/Timetable.py", title="Timetable", icon="🗓️"),
        st.Page("pages/Notices.py", title="Notices", icon="📢"),
        st.Page("pages/Analytics.py", title="Analytics", icon="📈"),
        st.Page("pages/Settings.py", title="Settings", icon="⚙️")
    ]
    
    # Sidebar User Profile Card Customization
    st.sidebar.markdown("<div style='padding-top: 15px;'></div>", unsafe_allow_html=True)
    
    # Profile photo logic
    user_profile = st.session_state.user
    avatar_b64 = None
    if user_profile.get("profile_image"):
        # If user uploaded a custom profile pic
        try:
            with open(user_profile["profile_image"], "rb") as f:
                avatar_b64 = base64.b64encode(f.read()).decode()
        except Exception:
            pass
            
    if not avatar_b64:
        # Fallback to the main logo
        logo_path = Path("assets/logo.png")
        if logo_path.exists():
            avatar_b64 = get_image_base64(str(logo_path))
            
    if avatar_b64:
        st.sidebar.markdown(f"""
        <div class="profile-img-container">
            <img class="profile-img" src="data:image/png;base64,{avatar_b64}">
            <h3 style="margin: 10px 0 2px 0; color: #ffffff; font-size: 20px;">{user_profile['full_name']}</h3>
            <span class="badge badge-academic">{user_profile['role']}</span>
        </div>
        """, unsafe_allow_html=True)
    else:
        st.sidebar.markdown(f"""
        <div class="profile-img-container">
            <div style="width: 80px; height: 80px; border-radius: 50%; background: linear-gradient(135deg, #8338ec, #45f3ff); margin: 0 auto; display: flex; align-items: center; justify-content: center; font-size: 28px; font-weight: bold; color: white;">
                {user_profile['full_name'][0].upper()}
            </div>
            <h3 style="margin: 10px 0 2px 0; color: #ffffff; font-size: 20px;">{user_profile['full_name']}</h3>
            <span class="badge badge-academic">{user_profile['role']}</span>
        </div>
        """, unsafe_allow_html=True)
        
    st.sidebar.markdown("---")
    
    pg = st.navigation(pages)
    pg.run()
    
    st.sidebar.markdown("---")
    
    # Global Sidebar Logout Trigger
    if st.sidebar.button("🔓 Sign Out", use_container_width=True):
        st.session_state.user = None
        st.session_state.chat_history = []
        st.toast("👋 Signed out successfully!")
        st.rerun()
