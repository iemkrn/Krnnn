import streamlit as st
import pandas as pd
import pickle
import os
from datetime import datetime

# PAGE SETTINGS
st.set_page_config(
    page_title="Student Performance Prediction",
    page_icon="🎓",
    layout="wide"
)

# LOAD MACHINE LEARNING MODEL
@st.cache_resource
def load_model():
    with open("student_model.pkl", "rb") as file:
        return pickle.load(file)

model = load_model()

# LOAD DATASET
data = pd.read_csv("student_data.csv")

# HISTORY FILE
history_file = "prediction_history.csv"

history_columns = [
    "date",
    "student_name",
    "study_hours",
    "attendance",
    "previous_marks",
    "assignment_marks",
    "sleep_hours",
    "predicted_marks",
    "performance"
]

if not os.path.exists(history_file):
    pd.DataFrame(columns=history_columns).to_csv(
        history_file, index=False
    )

# SIDEBAR NAVIGATION
st.sidebar.title("🎓 Student Analytics")

menu = st.sidebar.selectbox(
    "Select Page",
    [
        "Dashboard",
        "Student Prediction",
        "Prediction History",
        "About Project"
    ]
)

# =========================
# DASHBOARD
# =========================

if menu == "Dashboard":

    st.title("🎓 Student Performance Dashboard")

    st.write("AI-Based Academic Performance Analysis")

    st.divider()

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Students", len(data))

    col2.metric(
        "Average Marks",
        round(data["final_marks"].mean(), 2)
    )

    col3.metric(
        "Highest Marks",
        round(data["final_marks"].max(), 2)
    )

    col4.metric(
        "Average Attendance",
        f"{data['attendance'].mean():.1f}%"
    )

    st.divider()

    st.subheader("📚 Study Hours vs Final Marks")

    st.scatter_chart(
        data,
        x="study_hours",
        y="final_marks"
    )

    st.divider()

    st.subheader("📊 Attendance vs Final Marks")

    st.scatter_chart(
        data,
        x="attendance",
        y="final_marks"
    )

    st.divider()

    st.subheader("📈 Performance Distribution")

    performance = pd.cut(
        data["final_marks"],
        bins=[-1, 50, 75, 100],
        labels=[
            "Needs Improvement",
            "Good",
            "Excellent"
        ]
    )

    counts = performance.value_counts().reindex(
        ["Needs Improvement", "Good", "Excellent"],
        fill_value=0
    )

    st.bar_chart(counts)

    st.divider()

    st.subheader("📋 Student Dataset Preview")

    st.dataframe(
        data.head(20),
        use_container_width=True
    )

# =========================
# STUDENT PREDICTION
# =========================

elif menu == "Student Prediction":

    st.title("📋 Student Performance Prediction")

    with st.form("student_form"):

        name = st.text_input("Student Name")

        col1, col2 = st.columns(2)

        with col1:

            study_hours = st.slider(
                "Study Hours Per Day",
                0.0, 12.0, 5.0
            )

            attendance = st.slider(
                "Attendance Percentage",
                0, 100, 85
            )

            previous_marks = st.number_input(
                "Previous Exam Marks",
                0, 100, 65
            )

        with col2:

            assignment_marks = st.number_input(
                "Assignment Marks",
                0, 100, 80
            )

            sleep_hours = st.slider(
                "Sleep Hours Per Day",
                0.0, 12.0, 7.0
            )

        submit = st.form_submit_button(
            "🚀 Predict Student Performance"
        )

    if submit:

        if not name.strip():

            st.error("Please enter student name.")

        else:

            input_data = pd.DataFrame(
                [[
                    study_hours,
                    attendance,
                    previous_marks,
                    assignment_marks,
                    sleep_hours
                ]],
                columns=[
                    "study_hours",
                    "attendance",
                    "previous_marks",
                    "assignment_marks",
                    "sleep_hours"
                ]
            )

            prediction = float(model.predict(input_data)[0])

            prediction = max(0, min(100, prediction))

            if prediction >= 75:
                status = "Excellent"

            elif prediction >= 50:
                status = "Good"

            else:
                status = "Needs Improvement"

            # SAVE PREDICTION HISTORY

            new_record = pd.DataFrame([{
                "date": datetime.now().strftime(
                    "%d-%m-%Y %H:%M:%S"
                ),
                "student_name": name.strip(),
                "study_hours": study_hours,
                "attendance": attendance,
                "previous_marks": previous_marks,
                "assignment_marks": assignment_marks,
                "sleep_hours": sleep_hours,
                "predicted_marks": round(prediction, 2),
                "performance": status
            }])

            new_record.to_csv(
                history_file,
                mode="a",
                header=False,
                index=False
            )

            st.success("Prediction saved successfully!")

            st.subheader("🎯 Prediction Result")

            st.metric(
                "Predicted Final Marks",
                f"{prediction:.2f} / 100"
            )

            st.progress(int(prediction))

            if status == "Excellent":
                st.success("Excellent Performance!")

            elif status == "Good":
                st.info("Good Performance!")

            else:
                st.warning("Needs Improvement!")

            st.subheader("Student Information")

            st.write("Name:", name)
            st.write("Study Hours:", study_hours)
            st.write("Attendance:", str(attendance) + "%")
            st.write("Previous Marks:", previous_marks)
            st.write("Assignment Marks:", assignment_marks)
            st.write("Sleep Hours:", sleep_hours)

            st.info(
                "Your prediction has been added to Prediction History."
            )

# =========================
# PREDICTION HISTORY
# =========================

elif menu == "Prediction History":

    st.title("📜 Student Prediction History")

    st.write(
        "All previously predicted student performance records."
    )

    history = pd.read_csv(history_file)

    if history.empty:

        st.info("No prediction records available yet.")

    else:

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Total Predictions",
            len(history)
        )

        col2.metric(
            "Average Predicted Marks",
            round(history["predicted_marks"].mean(), 2)
        )

        col3.metric(
            "Highest Predicted Marks",
            round(history["predicted_marks"].max(), 2)
        )

        st.divider()

        st.subheader("📋 All Prediction Records")

        st.dataframe(
            history,
            use_container_width=True,
            hide_index=True
        )

        st.download_button(
            "⬇️ Download Prediction History",
            data=history.to_csv(index=False).encode("utf-8"),
            file_name="student_prediction_history.csv",
            mime="text/csv"
        )

        st.divider()

        st.subheader("📊 Student Prediction Analysis")

        st.bar_chart(
            history.set_index("student_name")[
                "predicted_marks"
            ]
        )

# =========================
# ABOUT PROJECT
# =========================

elif menu == "About Project":

    st.title("🎓 About Our Project")

    st.subheader(
        "AI-Based Student Performance Prediction System"
    )

    st.write("""
    Project Description:

    This project predicts student academic performance
    using Machine Learning.

    Programming Language:
    Python

    Framework:
    Streamlit

    Machine Learning Algorithm:
    Linear Regression

    Dataset:
    300 Simulated Student Records

    Libraries:
    Pandas, NumPy, Scikit-learn, Streamlit

    Main Features:

    1. Student Information
    2. Study Hours Analysis
    3. Attendance Analysis
    4. AI-Based Performance Prediction
    5. Prediction History
    6. Performance Analytics Dashboard

    Project Objective:

    To analyze student academic information and
    predict their expected final examination marks.
    """)
