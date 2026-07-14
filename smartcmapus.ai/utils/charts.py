import plotly.express as px
import plotly.graph_objects as go
import pandas as pd
from typing import Dict, Any

# Futuristic Theme Color Scheme
PRIMARY_BLUE = "#45f3ff"
SECONDARY_PURPLE = "#8338ec"
NEON_PINK = "#ff007f"
DARK_GRID = "#2a2c35"
TEXT_COLOR = "#f8f9fa"

def create_attendance_trend_chart(data: Dict[str, Any]) -> go.Figure:
    """Generates a line chart for Monthly Attendance Trend per department."""
    trends = data.get("attendance_trends", {})
    months = trends.get("months", [])
    
    if not months:
        # Fallback empty figure
        return go.Figure()
        
    df_list = []
    for dept, vals in trends.items():
        if dept != "months":
            for m, val in zip(months, vals):
                df_list.append({"Month": m, "Department": dept, "Attendance %": val})
                
    df = pd.DataFrame(df_list)
    
    fig = px.line(
        df, 
        x="Month", 
        y="Attendance %", 
        color="Department",
        color_discrete_sequence=[PRIMARY_BLUE, SECONDARY_PURPLE, NEON_PINK, "#00b4d8"],
        markers=True,
        title="Monthly Attendance Trend"
    )
    
    _apply_dark_theme_layout(fig)
    return fig

def create_student_distribution_chart(data: Dict[str, Any]) -> go.Figure:
    """Generates a doughnut/pie chart for Student Distribution by department."""
    departments = data.get("departments", [])
    if not departments:
        return go.Figure()
        
    df = pd.DataFrame(departments)
    fig = px.pie(
        df, 
        values="students", 
        names="name", 
        hole=0.45,
        color_discrete_sequence=[PRIMARY_BLUE, SECONDARY_PURPLE, "#00b4d8", NEON_PINK],
        title="Student Distribution by Department"
    )
    
    _apply_dark_theme_layout(fig)
    fig.update_traces(textposition='inside', textinfo='percent+label')
    return fig

def create_course_analytics_chart(data: Dict[str, Any]) -> go.Figure:
    """Generates a bar chart showing enrolled students and avg grades per course."""
    courses = data.get("courses", [])
    if not courses:
        return go.Figure()
        
    df = pd.DataFrame(courses)
    
    fig = px.bar(
        df,
        x="code",
        y="enrolled_students",
        color="average_grade",
        hover_data=["name", "instructor", "room"],
        color_discrete_sequence=px.colors.sequential.Purples_r,
        title="Course Enrolled Students & Performance Grades"
    )
    
    _apply_dark_theme_layout(fig)
    fig.update_layout(xaxis_title="Course Code", yaxis_title="Students Enrolled")
    return fig

def create_faculty_distribution_chart(data: Dict[str, Any]) -> go.Figure:
    """Generates a horizontal bar chart showing Faculty counts by department."""
    departments = data.get("departments", [])
    if not departments:
        return go.Figure()
        
    df = pd.DataFrame(departments)
    fig = px.bar(
        df, 
        x="faculty", 
        y="name", 
        orientation='h',
        color="faculty",
        color_continuous_scale=[[0, SECONDARY_PURPLE], [1, PRIMARY_BLUE]],
        title="Faculty Count per Department"
    )
    
    _apply_dark_theme_layout(fig)
    fig.update_layout(
        xaxis_title="Number of Faculty Members", 
        yaxis_title="Department",
        coloraxis_showscale=False
    )
    return fig

def create_monthly_performance_chart(data: Dict[str, Any]) -> go.Figure:
    """Generates an Area chart representing overall student monthly performance engagement."""
    trends = data.get("attendance_trends", {})
    months = trends.get("months", [])
    if not months:
        return go.Figure()
        
    # Calculate average performance/engagement metrics over months
    avg_engagement = []
    # Using dynamic mock combination of attendance averages as a base
    num_depts = len([k for k in trends.keys() if k != "months"])
    if num_depts > 0:
        for idx in range(len(months)):
            total_month_att = sum(vals[idx] for dept, vals in trends.items() if dept != "months")
            avg_engagement.append(round(total_month_att / num_depts, 2))
    else:
        avg_engagement = [0] * len(months)
        
    df = pd.DataFrame({
        "Month": months,
        "Engagement Index": avg_engagement
    })
    
    fig = px.area(
        df,
        x="Month",
        y="Engagement Index",
        color_discrete_sequence=[PRIMARY_BLUE],
        title="Monthly Student Engagement Index"
    )
    
    _apply_dark_theme_layout(fig)
    fig.update_traces(fillcolor="rgba(69, 243, 255, 0.15)")
    fig.update_layout(yaxis_title="Engagement Score (%)")
    return fig

def _apply_dark_theme_layout(fig: go.Figure):
    """Utility to style figures with transparent backgrounds and neon grids."""
    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color=TEXT_COLOR, family="Courier New, monospace, sans-serif"),
        title_font=dict(size=16, color=TEXT_COLOR, family="Arial, sans-serif"),
        legend=dict(
            font=dict(color=TEXT_COLOR),
            bgcolor="rgba(0,0,0,0)"
        ),
        xaxis=dict(
            gridcolor=DARK_GRID,
            zerolinecolor=DARK_GRID,
            tickfont=dict(color=TEXT_COLOR)
        ),
        yaxis=dict(
            gridcolor=DARK_GRID,
            zerolinecolor=DARK_GRID,
            tickfont=dict(color=TEXT_COLOR)
        ),
        margin=dict(l=40, r=20, t=50, b=40)
    )
