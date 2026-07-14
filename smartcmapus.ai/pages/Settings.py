import streamlit as st
from PIL import Image
from pathlib import Path
from utils.helpers import check_auth_redirect, inject_custom_css, sanitize_input
from utils.database import load_users, save_users
from utils.auth import hash_password, verify_password, validate_email_format, validate_password_strength

# Check session authentication
check_auth_redirect()
inject_custom_css()

user = st.session_state.user

st.markdown("<h1 style='color: #ffffff; background: linear-gradient(45deg, #ffffff, #45f3ff, #8338ec); -webkit-background-clip: text; -webkit-text-fill-color: transparent;'>⚙️ Portal Settings</h1>", unsafe_allow_html=True)
st.markdown("<p style='color: #a0aec0; margin-bottom: 25px;'>Manage your account details, security configurations, and theme preferences.</p>", unsafe_allow_html=True)

tab_profile, tab_security, tab_themes = st.tabs([
    "🧑‍💼 Edit Profile Info",
    "🔒 Security & Password",
    "🎨 Preferences"
])

with tab_profile:
    st.markdown("### 🧑‍💼 Personal Information")
    
    # Forms to edit personal details
    with st.form("edit_profile_form"):
        new_name = st.text_input("Full Name", value=user["full_name"]).strip()
        new_email = st.text_input("Email Address", value=user["email"]).strip()
        
        # Profile Picture Upload
        uploaded_file = st.file_uploader("Upload Profile Image (PNG / JPEG)", type=["png", "jpg", "jpeg"])
        
        submit_profile = st.form_submit_button("Save Changes")
        
        if submit_profile:
            if not new_name or not new_email:
                st.error("⚠️ Name and email fields cannot be empty.")
            elif not validate_email_format(new_email):
                st.error("⚠️ Invalid email format.")
            else:
                users = load_users()
                
                # Check if email is already taken by another user
                email_exists = False
                for u in users:
                    if u["email"] == new_email.lower() and u["user_id"] != user["user_id"]:
                        email_exists = True
                        break
                        
                if email_exists:
                    st.error("❌ Email is already registered to another account.")
                else:
                    # Find user record
                    for idx, u in enumerate(users):
                        if u["user_id"] == user["user_id"]:
                            # Handle avatar processing
                            avatar_path = u.get("profile_image")
                            if uploaded_file is not None:
                                try:
                                    img = Image.open(uploaded_file)
                                    # Create assets directory if missing
                                    assets_dir = Path("assets")
                                    assets_dir.mkdir(exist_ok=True)
                                    
                                    # Resize image to thumbnail
                                    img.thumbnail((300, 300))
                                    avatar_path = str(assets_dir / f"avatar_{user['user_id']}.png")
                                    img.save(avatar_path, "PNG")
                                except Exception as ex:
                                    st.error(f"⚠️ Failed to process avatar: {ex}")
                            
                            # Update records
                            users[idx]["full_name"] = new_name
                            users[idx]["email"] = new_email.lower()
                            users[idx]["profile_image"] = avatar_path
                            
                            # Save back to db
                            if save_users(users):
                                # Update session state
                                st.session_state.user = users[idx]
                                st.success("✅ Profile information successfully updated!")
                                st.toast("Profile synchronized.")
                                st.rerun()
                            else:
                                st.error("❌ Failed to write updates to database file.")
                            break

with tab_security:
    st.markdown("### 🔒 Security Configuration")
    
    with st.form("security_form"):
        curr_pwd = st.text_input("Current Password", type="password", placeholder="••••••••")
        new_pwd = st.text_input("New Password", type="password", placeholder="••••••••")
        conf_pwd = st.text_input("Confirm New Password", type="password", placeholder="••••••••")
        
        submit_sec = st.form_submit_button("Update Password")
        
        if submit_sec:
            if not curr_pwd or not new_pwd or not conf_pwd:
                st.error("⚠️ All password fields must be filled out.")
            elif new_pwd != conf_pwd:
                st.error("⚠️ The new password and confirmation do not match.")
            else:
                users = load_users()
                user_found = False
                
                for idx, u in enumerate(users):
                    if u["user_id"] == user["user_id"]:
                        user_found = True
                        
                        # Verify current password
                        # Load password hash from DB
                        db_hash = u["password"]
                        if not verify_password(curr_pwd, db_hash):
                            st.error("❌ Incorrect current password.")
                        else:
                            # Validate strength
                            is_strong, strength_msg = validate_password_strength(new_pwd)
                            if not is_strong:
                                st.error(f"⚠️ Strength error: {strength_msg}")
                            else:
                                # Hash and Save new password
                                users[idx]["password"] = hash_password(new_pwd)
                                if save_users(users):
                                    st.success("✅ Password updated successfully! Keep it secure.")
                                    st.toast("Credentials updated.")
                                else:
                                    st.error("❌ Failed to update credentials in database.")
                        break
                        
                if not user_found:
                    st.error("❌ User account record not found in system.")

with tab_themes:
    st.markdown("### 🎨 Theme Customization")
    
    accent_color = st.selectbox(
        "Neon Color Accent Theme",
        options=["Cyber Blue & Orchid Purple (Default)", "Emerald Green & Neon Teal", "Hot Pink & Crimson Glow"],
        help="Select custom visual theme palettes (Dashboard elements only)."
    )
    
    st.info("🎨 High-tech custom layouts are automatically applied via the `assets/styles.css` style sheets.")
