import streamlit as st
import pandas as pd
from utils.helpers import check_auth_redirect, inject_custom_css
from utils.database import load_campus_data

check_auth_redirect()
inject_custom_css()

campus_data = load_campus_data()
timetable = campus_data.get("timetable", [])

st.markdown("<h1 style='color: #ffffff; background: linear-gradient(45deg, #ffffff, #45f3ff, #8338ec); -webkit-background-clip: text; -webkit-text-fill-color: transparent;'>🗓️ Weekly Timetable</h1>", unsafe_allow_html=True)
st.markdown("<p style='color: #a0aec0; margin-bottom: 25px;'>Access the dynamic college schedule. Filter classes by day, subject, or room.</p>", unsafe_allow_html=True)

if not timetable:
    st.info("No timetable schedule loaded in database.")
else:
    df_tt = pd.DataFrame(timetable)
    
    # ------------------ FILTER CONTROLS ------------------
    st.markdown("### 🔍 Schedule Filters")
    col_f1, col_f2, col_f3 = st.columns(3)
    
    with col_f1:
        day_filter = st.selectbox("Select Day of Week", options=["All Days", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday"])
    with col_f2:
        subject_query = st.text_input("Search Course Code / Name", "").strip().lower()
    with col_f3:
        room_query = st.text_input("Search Classroom / Lab Location", "").strip().lower()
        
    # Apply filtering logic
    filtered_df = df_tt
    if day_filter != "All Days":
        filtered_df = filtered_df[filtered_df["day"] == day_filter]
    if subject_query:
        filtered_df = filtered_df[
            (filtered_df["course"].str.lower().str.contains(subject_query)) | 
            (filtered_df["code"].str.lower().str.contains(subject_query))
        ]
    if room_query:
        filtered_df = filtered_df[filtered_df["room"].str.lower().str.contains(room_query)]
        
    # ------------------ MATRIX / TABULAR GRID VIEW ------------------
    tab_matrix, tab_list = st.tabs(["🗓️ Grid Matrix View", "📋 Detailed Agenda List"])
    
    with tab_matrix:
        st.markdown("### 🎚️ Weekly Grid Matrix")
        
        # Build pivot table
        # We need days as columns/rows and time as the other axis
        try:
            # Clean duplicate indices before pivoting if any
            pivot_df = df_tt.pivot(index="time", columns="day", values="course")
            # Sort days logically
            ordered_days = [d for d in ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"] if d in pivot_df.columns]
            pivot_df = pivot_df[ordered_days]
            st.dataframe(pivot_df.fillna("-"), use_container_width=True)
            st.caption("ℹ️ Timetable cell displays Course Name. Filter above to narrow down queries.")
        except Exception:
            st.warning("⚠️ Could not generate a clean 2D grid matrix due to schedule overlaps. Please refer to the Detailed Agenda list below.")
            
    with tab_list:
        st.markdown("### 📋 Schedule Agenda Items")
        
        if not filtered_df.empty:
            for idx, item in filtered_df.iterrows():
                st.markdown(f"""
                <div class="glass-card" style="margin-bottom: 12px; border-left: 3px solid #8338ec;">
                    <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 6px;">
                        <span class="badge badge-academic" style="font-size: 12px; font-weight: bold; background: rgba(131, 56, 236, 0.15); color: #c084fc;">
                            {item['day']}
                        </span>
                        <span style="font-size: 13px; font-weight: bold; color: #45f3ff;">🕒 {item['time']}</span>
                    </div>
                    <h4 style="margin: 0 0 4px 0; color: #ffffff;">{item['course']} ({item['code']})</h4>
                    <div style="display: flex; justify-content: space-between; font-size: 13px; color: #cbd5e0;">
                        <span>🧑‍🏫 Instructor: <strong>{item['instructor']}</strong></span>
                        <span>🚪 Venue: <strong>{item['room']}</strong></span>
                    </div>
                </div>
                """, unsafe_allow_html=True)
        else:
            st.info("No courses match your filter settings.")
