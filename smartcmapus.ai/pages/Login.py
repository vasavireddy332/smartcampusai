import streamlit as st
from utils.auth import login_user, validate_email_format
from utils.helpers import inject_custom_css

# Page setup (inherited from app.py, but safe to configure CSS)
inject_custom_css()

# Center form container
col1, col2, col3 = st.columns([1, 2, 1])

with col2:
    st.markdown("<div style='text-align: center; margin-top: 30px;'>", unsafe_allow_html=True)
    st.markdown("<h1 style='font-size: 38px; font-weight: 850; background: linear-gradient(45deg, #ffffff, #45f3ff, #8338ec); -webkit-background-clip: text; -webkit-text-fill-color: transparent;'>SMART CAMPUS AI</h1>", unsafe_allow_html=True)
    st.markdown("<p style='color: #a0aec0; margin-bottom: 30px;'>Futuristic University Intelligence Portal</p>", unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)

    # Login Card Container
    with st.container(border=True):
        st.markdown("<h3 style='margin-bottom: 20px; text-align: center; color: #ffffff;'>Portal Access Sign-In</h3>", unsafe_allow_html=True)
        
        login_email = st.text_input("Campus Email Address", placeholder="e.g. student@smartcampus.edu").strip()
        login_password = st.text_input("Password", type="password", placeholder="••••••••")
        
        col_chk, col_forgot = st.columns([1, 1])
        with col_chk:
            remember_me = st.checkbox("Remember Me", value=True)
        with col_forgot:
            # Forgot Password Button (UI Only Simulation)
            forgot_clicked = st.button("Forgot Password?", type="secondary", key="forgot_pwd_btn")
            
        if forgot_clicked:
            if not login_email or not validate_email_format(login_email):
                st.info("💡 Enter your valid campus email address above first, then click Forgot Password to send a reset link.")
            else:
                st.success(f"📧 A password reset link has been dispatched to `{login_email}`.")
        
        st.markdown("<div style='margin-top: 15px;'></div>", unsafe_allow_html=True)
        
        # Submit Button
        if st.button("Access Dashboard", key="login_submit_btn"):
            if not login_email or not login_password:
                st.error("⚠️ Please fill in both email and password fields.")
            elif not validate_email_format(login_email):
                st.error("⚠️ Please enter a valid email address.")
            else:
                success, profile = login_user(login_email, login_password)
                if success and profile:
                    st.session_state.user = profile
                    st.toast(f"🔑 Welcome back, {profile['full_name']}!")
                    st.rerun()
                else:
                    st.error("❌ Authentication failed. Incorrect email or password.")
                    
    st.markdown("<div style='text-align: center; margin-top: 15px;'>", unsafe_allow_html=True)
    st.markdown("Don't have an account? Registered students/faculty can create one here:")
    if st.button("Register New Account", type="secondary", key="goto_register_btn"):
        st.switch_page("pages/Register.py")
    st.markdown("</div>", unsafe_allow_html=True)
