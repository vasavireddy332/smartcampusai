import streamlit as st
from datetime import datetime
from utils.helpers import check_auth_redirect, inject_custom_css, render_metric_card
from utils.database import load_campus_data
from utils.charts import create_student_distribution_chart, create_attendance_trend_chart

# Authenticate session
check_auth_redirect()
inject_custom_css()

# Load DB data
campus_data = load_campus_data()
stats = campus_data.get("campus_stats", {})
user = st.session_state.user

# Header section
st.markdown(f"""
<div class="welcome-banner">
    <div style="font-size: 14px; text-transform: uppercase; letter-spacing: 1.5px; color: #45f3ff; font-weight: bold;">
        Portal Core Dashboard
    </div>
    <h1 class="welcome-title">Welcome back, {user['full_name']}!</h1>
    <p class="welcome-text">
        System active. Last sync: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')} | Role: <strong>{user['role']}</strong>
    </p>
</div>
""", unsafe_allow_html=True)

# 1. Metric Cards Row
col_m1, col_m2, col_m3, col_m4 = st.columns(4)

with col_m1:
    st.markdown(
        render_metric_card("Total Students", f"{stats.get('total_students', 0)}", "Enrolled", "up"),
        unsafe_allow_html=True
    )
with col_m2:
    st.markdown(
        render_metric_card("Faculty Staff", f"{stats.get('total_faculty', 0)}", "Active Educators", ""),
        unsafe_allow_html=True
    )
with col_m3:
    st.markdown(
        render_metric_card("Avg Attendance", f"{stats.get('average_attendance', 0)}%", "Monthly target: 85%", "down" if stats.get('average_attendance', 0) < 85 else "up"),
        unsafe_allow_html=True
    )
with col_m4:
    st.markdown(
        render_metric_card("Active Courses", f"{stats.get('active_courses', 0)}", "Syllabus active", "up"),
        unsafe_allow_html=True
    )

st.markdown("<div style='margin-bottom: 25px;'></div>", unsafe_allow_html=True)

# 2. Main Content Split Layout
col_left, col_right = st.columns([5, 4])

with col_left:
    st.markdown("<h2 style='color: #ffffff; border-left: 4px solid #8338ec; padding-left: 10px;'>📢 Academic Notices</h2>", unsafe_allow_html=True)
    
    notices = campus_data.get("notices", [])
    if notices:
        for item in notices[:3]: # Limit to top 3
            priority_color = "#45f3ff"
            if item.get("priority") == "High":
                priority_color = "#ff007f"
            elif item.get("priority") == "Medium":
                priority_color = "#8338ec"
                
            badge_class = f"badge-{item.get('category', 'general').lower()}"
            
            st.markdown(f"""
            <div class="glass-card" style="margin-bottom: 12px; border-left: 3px solid {priority_color};">
                <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 8px;">
                    <span class="badge {badge_class}">{item.get('category')}</span>
                    <span style="font-size: 11px; color: #a0aec0;">📅 {item.get('date')}</span>
                </div>
                <h4 style="margin: 0 0 5px 0; color: #ffffff;">{item.get('title')}</h4>
                <p style="margin: 0; font-size: 13px; color: #cbd5e0; line-height: 1.4;">{item.get('content')}</p>
                <div style="font-size: 11px; color: #718096; margin-top: 8px; text-align: right;">
                    Posted by: <em>{item.get('posted_by')}</em>
                </div>
            </div>
            """, unsafe_allow_html=True)
    else:
        st.info("No active announcements at the moment.")
        
    st.markdown("<div style='margin-bottom: 25px;'></div>", unsafe_allow_html=True)
    
    # Graphs inside Dashboard
    st.markdown("<h2 style='color: #ffffff; border-left: 4px solid #8338ec; padding-left: 10px;'>📈 Performance Analytics</h2>", unsafe_allow_html=True)
    
    # Embed attendance trend chart
    attendance_fig = create_attendance_trend_chart(campus_data)
    st.plotly_chart(attendance_fig, use_container_width=True)

with col_right:
    st.markdown("<h2 style='color: #ffffff; border-left: 4px solid #45f3ff; padding-left: 10px;'>🗓️ Calendar & Events</h2>", unsafe_allow_html=True)
    
    # Interactive calendar / upcoming events layout
    events = campus_data.get("events", [])
    if events:
        for ev in events[:2]:
            st.markdown(f"""
            <div class="glass-card" style="margin-bottom: 10px;">
                <div style="font-size: 12px; font-weight: bold; color: #45f3ff; margin-bottom: 4px;">📅 {ev.get('date')} | ⏰ {ev.get('time')}</div>
                <h4 style="margin: 0 0 5px 0; color: #ffffff;">{ev.get('title')}</h4>
                <p style="margin: 0 0 4px 0; font-size: 13px; color: #cbd5e0;">📍 <em>{ev.get('venue')}</em></p>
                <p style="margin: 0; font-size: 12px; color: #a0aec0; line-height: 1.3;">{ev.get('description')}</p>
            </div>
            """, unsafe_allow_html=True)
    else:
        st.info("No upcoming campus events.")
        
    st.markdown("<div style='margin-bottom: 25px;'></div>", unsafe_allow_html=True)
    
    # Quick Actions Matrix
    st.markdown("<h2 style='color: #ffffff; border-left: 4px solid #45f3ff; padding-left: 10px;'>⚡ Quick Links</h2>", unsafe_allow_html=True)
    
    with st.container(border=True):
        st.markdown("<p style='font-size: 14px; margin-bottom: 15px; color: #a0aec0;'>Execute portal commands immediately:</p>", unsafe_allow_html=True)
        
        # Col layout for action buttons
        col_act1, col_act2 = st.columns(2)
        
        with col_act1:
            if st.button("💬 Consult AI", key="dash_btn_ai", help="Open chatbot"):
                st.switch_page("pages/AI_Assistant.py")
            if st.button("🗓️ Class Schedule", key="dash_btn_tt", help="View classes"):
                st.switch_page("pages/Timetable.py")
        with col_act2:
            if st.button("📅 Attendance Logs", key="dash_btn_att", help="Track logs"):
                st.switch_page("pages/Attendance.py")
            if st.button("📈 Metric Analytics", key="dash_btn_an", help="Open charts"):
                st.switch_page("pages/Analytics.py")
                
    st.markdown("<div style='margin-bottom: 20px;'></div>", unsafe_allow_html=True)
    
    # Embed Student Distribution Chart
    dist_fig = create_student_distribution_chart(campus_data)
    st.plotly_chart(dist_fig, use_container_width=True)
