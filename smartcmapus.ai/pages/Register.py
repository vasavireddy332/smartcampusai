import streamlit as st
from utils.auth import register_user
from utils.helpers import inject_custom_css

inject_custom_css()

# Center form container
col1, col2, col3 = st.columns([1, 2, 1])

with col2:
    st.markdown("<div style='text-align: center; margin-top: 20px;'>", unsafe_allow_html=True)
    st.markdown("<h1 style='font-size: 38px; font-weight: 850; background: linear-gradient(45deg, #ffffff, #45f3ff, #8338ec); -webkit-background-clip: text; -webkit-text-fill-color: transparent;'>REGISTRATION</h1>", unsafe_allow_html=True)
    st.markdown("<p style='color: #a0aec0; margin-bottom: 25px;'>Create your Smart Campus profile</p>", unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)

    with st.container(border=True):
        st.markdown("<h3 style='margin-bottom: 20px; text-align: center; color: #ffffff;'>Account Registration</h3>", unsafe_allow_html=True)
        
        full_name = st.text_input("Full Name", placeholder="e.g. John Doe").strip()
        email = st.text_input("Campus Email Address", placeholder="e.g. j.doe@smartcampus.edu").strip()
        
        role = st.selectbox(
            "Account Role",
            options=["Student", "Faculty", "Admin"],
            help="Select your designation on campus."
        )
        
        col_p1, col_p2 = st.columns([1, 1])
        with col_p1:
            password = st.text_input("Password", type="password", placeholder="••••••••")
        with col_p2:
            confirm_password = st.text_input("Confirm Password", type="password", placeholder="••••••••")
            
        st.markdown("<div style='margin-top: 15px;'></div>", unsafe_allow_html=True)
        
        if st.button("Complete Registration", key="register_submit_btn"):
            if not full_name or not email or not password or not confirm_password:
                st.error("⚠️ All registration fields must be filled out.")
            elif password != confirm_password:
                st.error("⚠️ Passwords do not match. Please verify passwords.")
            else:
                success, message = register_user(
                    full_name=full_name,
                    email=email,
                    password=password,
                    role=role
                )
                if success:
                    st.success(f"🎉 {message}")
                    st.info("ℹ️ Redirecting you to the Login screen...")
                    # Give a quick button or switch page
                    st.switch_page("pages/Login.py")
                else:
                    st.error(f"❌ Registration Failed: {message}")
                    
    st.markdown("<div style='text-align: center; margin-top: 15px;'>", unsafe_allow_html=True)
    st.markdown("Already registered on the campus database?")
    if st.button("Sign In to Existing Account", type="secondary", key="goto_login_btn"):
        st.switch_page("pages/Login.py")
    st.markdown("</div>", unsafe_allow_html=True)
