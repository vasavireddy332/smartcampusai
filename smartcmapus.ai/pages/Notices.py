import streamlit as st
from datetime import date
from utils.helpers import check_auth_redirect, inject_custom_css
from utils.database import load_campus_data, save_campus_data

check_auth_redirect()
inject_custom_css()

user = st.session_state.user
campus_data = load_campus_data()
notices = campus_data.get("notices", [])

st.markdown("<h1 style='color: #ffffff; background: linear-gradient(45deg, #ffffff, #45f3ff, #8338ec); -webkit-background-clip: text; -webkit-text-fill-color: transparent;'>📢 Campus Notices</h1>", unsafe_allow_html=True)
st.markdown("<p style='color: #a0aec0; margin-bottom: 25px;'>Stay up to date with the latest campus announcements, academic schedules, and exams.</p>", unsafe_allow_html=True)

# ------------------ DUAL ROLE LAYOUT ------------------
# If user is Faculty or Admin, show notice builder form
if user["role"] in ["Faculty", "Admin"]:
    with st.expander("🛠️ Publish New Notice (Faculty & Admin Portal)"):
        with st.form("new_notice_form"):
            title = st.text_input("Notice Title", placeholder="e.g. Midterm Grades Release Date").strip()
            
            col_t1, col_t2 = st.columns(2)
            with col_t1:
                category = st.selectbox("Category", options=["Academic", "Exam", "Events", "General"])
            with col_t2:
                priority = st.selectbox("Priority Level", options=["Low", "Medium", "High"])
                
            content = st.text_area("Detailed Notice Content", placeholder="Write announcement details here...").strip()
            
            submit_notice = st.form_submit_button("Publish Announcement")
            
            if submit_notice:
                if not title or not content:
                    st.error("⚠️ Title and Content are required.")
                else:
                    new_id = len(notices) + 1
                    new_post = {
                        "id": new_id,
                        "title": title,
                        "category": category,
                        "date": date.today().isoformat(),
                        "content": content,
                        "posted_by": user["full_name"],
                        "priority": priority
                    }
                    notices.insert(0, new_post)  # Prepend for recency
                    campus_data["notices"] = notices
                    
                    if save_campus_data(campus_data):
                        st.success(f"🎉 Notice successfully published! Title: **{title}**")
                        st.toast("Bulletin updated.")
                    else:
                        st.error("❌ Failed to save notice in database file.")

# ------------------ VIEW AND FILTER PORTAL ------------------
st.markdown("### 🔍 Browse Bulletin Board")

# Search and filter options
col_s1, col_s2 = st.columns([2, 1])
with col_s1:
    search_query = st.text_input("Search announcements by keyword...", "").strip().lower()
with col_s2:
    selected_tag = st.selectbox("Filter by Category", options=["All Categories", "Academic", "Exam", "Events", "General"])

# Filter notices logic
filtered_notices = notices

if selected_tag != "All Categories":
    filtered_notices = [n for n in filtered_notices if n.get("category") == selected_tag]
    
if search_query:
    filtered_notices = [
        n for n in filtered_notices 
        if search_query in n.get("title", "").lower() or search_query in n.get("content", "").lower()
    ]

# Render notices
if filtered_notices:
    for n in filtered_notices:
        priority = n.get("priority", "Low")
        border_color = "rgba(255, 255, 255, 0.1)"
        if priority == "High":
            border_color = "#ff007f"
        elif priority == "Medium":
            border_color = "#8338ec"
            
        badge_style = f"badge-{n.get('category', 'general').lower()}"
        
        st.markdown(f"""
        <div class="glass-card" style="border-left: 4px solid {border_color}; margin-bottom: 15px;">
            <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 10px;">
                <span class="badge {badge_style}">{n.get('category')}</span>
                <div style="font-size: 12px; color: #a0aec0;">
                    <span>📅 {n.get('date')}</span> | 
                    <span>⚠️ Priority: <strong style="color: {border_color};">{priority}</strong></span>
                </div>
            </div>
            <h3 style="margin: 0 0 8px 0; color: #ffffff;">{n.get('title')}</h3>
            <p style="margin: 0 0 10px 0; font-size: 14px; color: #cbd5e0; line-height: 1.5; text-align: justify;">
                {n.get('content')}
            </p>
            <hr style="border-top: 1px solid rgba(255, 255, 255, 0.05); margin: 8px 0;"/>
            <div style="display: flex; justify-content: space-between; font-size: 11px; color: #718096;">
                <span>Issuer ID: #{n.get('id', 0)}</span>
                <span>Posted by: <em>{n.get('posted_by')}</em></span>
            </div>
        </div>
        """, unsafe_allow_html=True)
else:
    st.info("No announcements match your search parameters.")
