
import streamlit as st
from database import get_all_students

st.set_page_config(
    page_title="Student Prediction",
    page_icon="🔮"
)

st.title("🔮 Student Performance Prediction")
st.write("Predict student performance using academic details.")

students = get_all_students()

if students:
    student_names = [
        f"{s.get('name', 'Unknown')} ({s.get('roll_no', '')})"
        for s in students
    ]

    selected = st.selectbox("Select Student", range(len(students)),
                            format_func=lambda i: student_names[i])

    student = students[selected]

    attendance = student.get("attendance", 0)
    marks = student.get("marks", 0)
    study_hours = student.get("study_hours", 0)

    st.subheader("Student Details")
    st.write("Name:", student.get("name", ""))
    st.write("Roll Number:", student.get("roll_no", ""))
    st.write("Attendance:", attendance, "%")
    st.write("Marks:", marks, "%")
    st.write("Study Hours:", study_hours)

    if st.button("Predict Performance"):
        score = (marks * 0.6) + (attendance * 0.3) + (min(study_hours, 10) * 10 * 0.1)

        if score >= 75:
            st.success("High Performance 🎉")
        elif score >= 50:
            st.warning("Medium Performance 👍")
        else:
            st.error("Low Performance ⚠️")

        st.metric("Performance Score", f"{score:.2f}%")

else:
    st.info("Please add a student first.")
