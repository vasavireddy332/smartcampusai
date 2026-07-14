import streamlit as st
from datetime import date
from utils.helpers import check_auth_redirect, inject_custom_css
from utils.database import load_campus_data, save_campus_data

# Access control
check_auth_redirect()
inject_custom_css()

user = st.session_state.user
campus_data = load_campus_data()
attendance_logs = campus_data.get("attendance_logs", [])
courses = campus_data.get("courses", [])

# Title
st.markdown("<h1 style='color: #ffffff; background: linear-gradient(45deg, #ffffff, #45f3ff, #8338ec); -webkit-background-clip: text; -webkit-text-fill-color: transparent;'>📅 Attendance Management</h1>", unsafe_allow_html=True)
st.markdown(f"<p style='color: #a0aec0; margin-bottom: 25px;'>Role: <strong>{user['role']}</strong> | Portal for student records tracking.</p>", unsafe_allow_html=True)

if user["role"] == "Student":
    # ------------------ STUDENT VIEW ------------------
    st.markdown("### 📊 My Attendance Performance")
    
    # Filter logs for current student
    student_logs = [log for log in attendance_logs if log.get("student_name").lower() == user["full_name"].lower()]
    
    if student_logs:
        total_sessions = len(student_logs)
        present_sessions = sum(1 for log in student_logs if log.get("status") == "Present")
        absent_sessions = total_sessions - present_sessions
        attendance_percentage = round((present_sessions / total_sessions) * 100, 2)
        
        # Display performance indicators
        col_s1, col_s2, col_s3, col_s4 = st.columns(4)
        with col_s1:
            st.metric("Total Classes Tracked", total_sessions)
        with col_s2:
            st.metric("Present Count", present_sessions)
        with col_s3:
            st.metric("Absent Count", absent_sessions)
        with col_s4:
            st.metric("Attendance Score", f"{attendance_percentage}%")
            
        st.markdown("<div style='margin-bottom: 20px;'></div>", unsafe_allow_html=True)
        st.markdown("### 📋 Class Logs History")
        
        # Display logs in dataframe
        import pandas as pd
        df = pd.DataFrame(student_logs)
        df.columns = ["Date", "Course Code", "Student Name", "Status"]
        # styling status column
        st.dataframe(df, use_container_width=True, hide_index=True)
    else:
        st.info("ℹ️ No attendance records found under your profile name in the database.")
        
else:
    # ------------------ FACULTY / ADMIN VIEW ------------------
    tab_view, tab_record = st.tabs(["📋 View Attendance Logs", "📝 Record Course Attendance"])
    
    with tab_view:
        st.markdown("### 🔍 Search Student Records")
        
        if attendance_logs:
            import pandas as pd
            df_all = pd.DataFrame(attendance_logs)
            df_all.columns = ["Date", "Course Code", "Student Name", "Status"]
            
            # Filters
            search_query = st.text_input("Filter by Student Name", "").strip().lower()
            course_filter = st.selectbox("Filter by Course", options=["All Courses"] + [c["code"] for c in courses])
            
            filtered_df = df_all
            if search_query:
                filtered_df = filtered_df[filtered_df["Student Name"].str.lower().str.contains(search_query)]
            if course_filter != "All Courses":
                filtered_df = filtered_df[filtered_df["Course Code"] == course_filter]
                
            st.dataframe(filtered_df, use_container_width=True, hide_index=True)
            
            # Simple Statistics
            total_records = len(filtered_df)
            if total_records > 0:
                p_count = len(filtered_df[filtered_df["Status"] == "Present"])
                p_rate = round((p_count / total_records) * 100, 1)
                st.markdown(f"**Filtered Summary:** Total entries: `{total_records}` | Present: `{p_count}` | Average Attendance: `{p_rate}%`")
        else:
            st.info("No attendance records in system database.")
            
    with tab_record:
        st.markdown("### ✍️ Record Daily Class attendance")
        
        with st.form(key="record_attendance_form"):
            # Fields
            selected_course = st.selectbox("Select Course", options=[f"{c['code']} - {c['name']}" for c in courses])
            selected_date = st.date_input("Attendance Date", value=date.today())
            
            # Enter student detail
            student_name_input = st.text_input("Student Full Name", placeholder="e.g. Demo Student").strip()
            attendance_status = st.radio("Status", options=["Present", "Absent"], horizontal=True)
            
            submit_btn = st.form_submit_button("Record Entry")
            
            if submit_btn:
                if not student_name_input:
                    st.error("⚠️ Please specify the student's name.")
                else:
                    course_code = selected_course.split(" - ")[0]
                    new_entry = {
                        "date": selected_date.isoformat(),
                        "course": course_code,
                        "student_name": student_name_input,
                        "status": attendance_status
                    }
                    
                    # Append and save
                    attendance_logs.insert(0, new_entry) # Put at beginning
                    campus_data["attendance_logs"] = attendance_logs
                    
                    if save_campus_data(campus_data):
                        st.success(f"✅ Attendance recorded successfully for **{student_name_input}** - {course_code} as **{attendance_status}**!")
                        # reload page to update views
                        st.toast("Database updated.")
                    else:
                        st.error("❌ Failed to save record in database file.")
