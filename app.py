import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="EduRisk Analytics - Lab 06",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)


def load_student_data():
    try:
        data = pd.read_csv("students.csv")
        return data
    except FileNotFoundError:
        st.error(
            "students.csv was not found. Please place it in the same folder as app.py."
        )
        st.stop()


student_df = load_student_data()


def get_risk_level(score, attendance):
    if score < 60 or attendance < 60:
        return "High Risk"
    elif score < 75 or attendance < 75:
        return "Medium Risk"
    else:
        return "Low Risk"


student_df["Risk Level"] = student_df.apply(
    lambda row: get_risk_level(
        row["Score"],
        row["Attendance"]
    ),
    axis=1
)

if "risk_history" not in st.session_state:
    st.session_state["risk_history"] = []

with st.sidebar:
    st.title("EduRisk Analytics")
    st.caption("Student Risk Monitor")

    selected_page = st.radio(
        "Navigation",
        ["Home", "Dashboard", "Student Data", "Risk Checker", "About"]
    )

    st.divider()
    st.caption("Version: Lab 06")

if selected_page == "Home":
    st.title("🎓 EduRisk Analytics")
    st.subheader("Professional Student Risk Monitoring Frontend")

    st.write(
        "EduRisk Analytics is a Streamlit frontend app designed to support "
        "academic monitoring and student support decisions."
    )

    st.divider()

    st.subheader("Project Purpose")
    st.write(
        "This app helps users explore student performance patterns using "
        "attendance, score, course, and risk-level information."
    )

    st.subheader("Lab 06 Focus")
    st.markdown(
        """
        - Professional UI polish
        - Improved page structure
        - Custom Streamlit theme
        - GitHub preparation
        - Streamlit Cloud deployment
        """
    )

    st.success("Lab 06 app is ready for polish and deployment.")

elif selected_page == "Dashboard":
    st.title("Interactive Student Performance Dashboard")

    st.write(
        "Use filters to explore student performance by course, risk level, "
        "and attendance. The dashboard updates based on your selections."
    )

    st.divider()

    st.subheader("Dashboard Filters")

    filter_col1, filter_col2, filter_col3 = st.columns(3)

    with filter_col1:
        course_options = ["All"] + sorted(student_df["Course"].unique())
        selected_course = st.selectbox(
            "Filter by Course",
            course_options
        )

    with filter_col2:
        risk_options = ["All"] + sorted(student_df["Risk Level"].unique())
        selected_risk = st.selectbox(
            "Filter by Risk Level",
            risk_options
        )

    with filter_col3:
        minimum_attendance = st.slider(
            "Minimum Attendance",
            0,
            100,
            0
        )

    filtered_df = student_df.copy()

    if selected_course != "All":
        filtered_df = filtered_df[
            filtered_df["Course"] == selected_course
        ]

    if selected_risk != "All":
        filtered_df = filtered_df[
            filtered_df["Risk Level"] == selected_risk
        ]

    filtered_df = filtered_df[
        filtered_df["Attendance"] >= minimum_attendance
    ]

    if filtered_df.empty:
        st.warning("No records match the selected filters.")
    else:
        st.success(f"Showing {len(filtered_df)} record(s).")

    st.divider()
    st.subheader("Filtered Metrics")

    filtered_total_students = len(filtered_df)

    if filtered_total_students > 0:
        filtered_average_score = filtered_df["Score"].mean()
        filtered_average_attendance = filtered_df["Attendance"].mean()
        filtered_high_risk_students = filtered_df[
            filtered_df["Risk Level"] == "High Risk"
        ].shape[0]
    else:
        filtered_average_score = 0
        filtered_average_attendance = 0
        filtered_high_risk_students = 0

    metric_col1, metric_col2, metric_col3, metric_col4 = st.columns(4)

    with metric_col1:
        st.metric("Filtered Students", filtered_total_students)

    with metric_col2:
        st.metric("Avg. Score", round(filtered_average_score, 2))

    with metric_col3:
        st.metric(
            "Avg. Attendance",
            f"{round(filtered_average_attendance, 2)}%"
        )

    with metric_col4:
        st.metric("High Risk Count", filtered_high_risk_students)

    st.divider()
    st.subheader("Course Summary")

    if filtered_total_students > 0:
        course_summary = filtered_df.groupby("Course").agg(
            Students=("Student Name", "count"),
            Average_Score=("Score", "mean"),
            Average_Attendance=("Attendance", "mean"),
            Average_Study_Hours=("Study Hours", "mean")
        ).reset_index()

        st.dataframe(course_summary, use_container_width=True)
    else:
        st.info("No course summary available for the selected filters.")

    st.divider()
    st.subheader("Risk Level Summary")

    if filtered_total_students > 0:
        risk_summary = filtered_df["Risk Level"].value_counts().reset_index()
        risk_summary.columns = ["Risk Level", "Students"]

        st.dataframe(risk_summary, use_container_width=True)
    else:
        st.info("No risk summary available for the selected filters.")

    st.divider()
    st.subheader("Streamlit Charts")

    chart_col1, chart_col2 = st.columns(2)

    with chart_col1:
        st.write("Student Scores")

        if filtered_total_students > 0:
            score_chart = filtered_df.set_index("Student Name")["Score"]
            st.bar_chart(score_chart)
        else:
            st.info("No score chart available.")

    with chart_col2:
        st.write("Students by Course")

        if filtered_total_students > 0:
            course_count = filtered_df["Course"].value_counts()
            st.bar_chart(course_count)
        else:
            st.info("No course count chart available.")

    st.divider()
    st.subheader("Interactive Plotly Charts")

    plotly_col1, plotly_col2 = st.columns(2)

    with plotly_col1:
        st.write("Risk Level Distribution")

        if filtered_total_students > 0:
            risk_summary_chart = filtered_df["Risk Level"].value_counts().reset_index()
            risk_summary_chart.columns = ["Risk Level", "Students"]

            fig_risk = px.bar(
                risk_summary_chart,
                x="Risk Level",
                y="Students",
                color="Risk Level",
                title="Risk Level Distribution",
                color_discrete_map={
                    "Low Risk": "#16A34A",
                    "Medium Risk": "#F59E0B",
                    "High Risk": "#DC2626"
                }
            )

            st.plotly_chart(fig_risk, use_container_width=True)
        else:
            st.info("No risk distribution chart available.")

    with plotly_col2:
        st.write("Student Scores by Risk Level")

        if filtered_total_students > 0:
            fig_score = px.bar(
                filtered_df,
                x="Student Name",
                y="Score",
                color="Risk Level",
                title="Student Scores by Risk Level",
                color_discrete_map={
                    "Low Risk": "#16A34A",
                    "Medium Risk": "#F59E0B",
                    "High Risk": "#DC2626"
                }
            )

            st.plotly_chart(fig_score, use_container_width=True)
        else:
            st.info("No score chart available.")

    st.divider()
    st.subheader("Filtered Student Records")

    if filtered_total_students > 0:
        st.dataframe(filtered_df, use_container_width=True)
    else:
        st.info("No student records to display.")

    st.divider()

    st.info(
        "Ethical Reminder: Student risk indicators should support "
        "early academic intervention, not punish or label students."
    )

elif selected_page == "Student Data":
    st.title("Student Data")

    st.write(
        "View and inspect the dataset used by EduRisk Analytics."
    )

    st.divider()

    st.subheader("Data Inspection")

    st.write("Rows and Columns:", student_df.shape)

    st.write("Column Names:")
    st.write(student_df.columns.tolist())

    st.write("First 5 Rows:")
    st.dataframe(student_df.head(), use_container_width=True)

    st.divider()

    st.subheader("Full Student Dataset")
    st.dataframe(student_df, use_container_width=True)

elif selected_page == "Risk Checker":
    st.title("Single Student Risk Checker")

    st.write(
        "Enter student information to check risk level. "
        "The result is based on score and attendance."
    )

    st.info(
        "This tool is for academic support. Risk results should help students, "
        "not label or punish them."
    )

    with st.form("risk_checker_form"):
        input_name = st.text_input("Student Name")
        input_score = st.number_input("Score", 0, 100, 50)
        input_attendance = st.number_input("Attendance", 0, 100, 50)

        submitted = st.form_submit_button("Check Risk")

    if submitted:
        if input_name.strip() == "":
            st.warning("Please enter the student name.")
        else:
            risk_result = get_risk_level(
                input_score,
                input_attendance
            )

            result = {
                "Student Name": input_name.strip(),
                "Score": input_score,
                "Attendance": input_attendance,
                "Risk Level": risk_result
            }

            st.session_state["risk_history"].append(result)

            if risk_result == "Low Risk":
                st.success("Risk Level: Low Risk")
                st.write("Student appears on track.")
            elif risk_result == "Medium Risk":
                st.warning("Risk Level: Medium Risk")
                st.write("Monitor progress and provide guidance.")
            else:
                st.error("Risk Level: High Risk")
                st.write("Student may need additional support.")

            st.write("Student Name:", input_name.strip())
            st.write("Score:", input_score)
            st.write("Attendance:", input_attendance)

    st.subheader("Recent Risk Checks")

    if len(st.session_state["risk_history"]) > 0:
        history_df = pd.DataFrame(
            st.session_state["risk_history"]
        )

        st.dataframe(history_df, use_container_width=True)

        if st.button("Clear History"):
            st.session_state["risk_history"] = []
            st.success("Risk check history cleared.")
    else:
        st.info("No risk checks yet.")

    st.info(
        "Use this result as a support signal only. "
        "Final decisions should include teacher judgment and student context."
    )

else:
    st.title("About EduRisk Analytics")

    st.write(
        "This project is part of the Web App Development for Data Science course."
    )

    st.divider()

    st.subheader("Course Information")
    st.markdown(
        """
        - Course: Web App Development for Data Science
        - Programme: Data Science and Engineering
        - Semester Project: EduRisk Analytics
        - Current Lab: Lab 06
        - Topic: Professional Polish and Frontend Deployment
        """
    )

    st.subheader("Tools Used")
    st.markdown(
        """
        - Python
        - Streamlit
        - Pandas
        - Plotly
        - GitHub
        - Streamlit Community Cloud
        """
    )

    st.subheader("Ethical Reminder")
    st.info(
        "Risk indicators should support academic intervention, "
        "not replace human judgment."
    )
