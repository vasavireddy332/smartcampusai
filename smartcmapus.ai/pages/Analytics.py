import streamlit as st
from utils.helpers import check_auth_redirect, inject_custom_css
from utils.database import load_campus_data
from utils import charts

# Security check
check_auth_redirect()
inject_custom_css()

# Load DB data
campus_data = load_campus_data()

st.markdown("<h1 style='color: #ffffff; background: linear-gradient(45deg, #ffffff, #45f3ff, #8338ec); -webkit-background-clip: text; -webkit-text-fill-color: transparent;'>📈 Campus Analytics</h1>", unsafe_allow_html=True)
st.markdown("<p style='color: #a0aec0; margin-bottom: 25px;'>Analyze key campus performance matrices, student distributions, faculty ratios, and attendance trends.</p>", unsafe_allow_html=True)

# Create layout tabs
tab_att, tab_acad, tab_demo = st.tabs([
    "📅 Attendance & Engagement",
    "📚 Academic & Course Stats",
    "👥 Demographics & Faculty"
])

with tab_att:
    st.markdown("### 📅 Monthly Attendance Trends & Student Engagement")
    st.markdown("This tab displays monthly average attendance ratios categorized by department, alongside computed campus engagement indexes.")
    
    col_a1, col_a2 = st.columns([1, 1])
    
    with col_a1:
        # 1. Attendance Trend Line Chart
        att_trend_fig = charts.create_attendance_trend_chart(campus_data)
        st.plotly_chart(att_trend_fig, use_container_width=True)
        
    with col_a2:
        # 2. Monthly Performance / Engagement Area Chart
        monthly_perf_fig = charts.create_monthly_performance_chart(campus_data)
        st.plotly_chart(monthly_perf_fig, use_container_width=True)
        
    # Insights box
    st.markdown("""
    <div class="glass-card">
        <h4 style="margin-top: 0; color: #45f3ff;">💡 Attendance Insights</h4>
        <p style="color: #cbd5e0; margin-bottom: 0;">
            The <strong>Computer Science & Engineering (CSE)</strong> department maintains the highest average attendance at <strong>88.2%</strong>. 
            Overall campus engagement peaked in January and March, showing a slight decrease towards the pre-examination weeks in April. 
            Targeted reminders have been activated for courses showing attendance averages below the 80% threshold.
        </p>
    </div>
    """, unsafe_allow_html=True)

with tab_acad:
    st.markdown("### 📚 Syllabus & Course Metrics")
    st.markdown("Review enrollment counts and performance distributions across the college's core curricula.")
    
    # 3. Course Enrolled and Grades Bar Chart
    course_fig = charts.create_course_analytics_chart(campus_data)
    st.plotly_chart(course_fig, use_container_width=True)
    
    st.markdown("""
    <div class="glass-card">
        <h4 style="margin-top: 0; color: #8338ec;">📈 Academic Metrics Summary</h4>
        <p style="color: #cbd5e0; margin-bottom: 0;">
            The most popular course is <strong>CSE-301: Artificial Intelligence & Machine Learning</strong> with 120 enrolled students, boasting an average performance of <strong>A-</strong>. 
            Data indicating grade performance highlights that course modules with hands-on lab sessions (e.g., Cloud Computing IT-304) reflect higher overall performance matrices than theoretical examinations.
        </p>
    </div>
    """, unsafe_allow_html=True)

with tab_demo:
    st.markdown("### 👥 Student and Faculty Distribution")
    st.markdown("View student distribution percentages alongside teacher-to-student ratios across primary departments.")
    
    col_d1, col_d2 = st.columns([1, 1])
    
    with col_d1:
        # 4. Student Distribution Doughnut Chart
        student_dist_fig = charts.create_student_distribution_chart(campus_data)
        st.plotly_chart(student_dist_fig, use_container_width=True)
        
    with col_d2:
        # 5. Faculty Count Horizontal Bar Chart
        faculty_dist_fig = charts.create_faculty_distribution_chart(campus_data)
        st.plotly_chart(faculty_dist_fig, use_container_width=True)
        
    st.markdown("""
    <div class="glass-card">
        <h4 style="margin-top: 0; color: #45f3ff;">📊 Demographic Distributions</h4>
        <p style="color: #cbd5e0; margin-bottom: 0;">
            The <strong>Computer Science (CSE)</strong> and <strong>Electronics (ECE)</strong> departments constitute approximately <strong>62%</strong> of the total student body. 
            The general student-to-faculty ratio averages <strong>15:1</strong> across the college, ensuring optimal supervision and mentoring access for undergraduate projects.
        </p>
    </div>
    """, unsafe_allow_html=True)
