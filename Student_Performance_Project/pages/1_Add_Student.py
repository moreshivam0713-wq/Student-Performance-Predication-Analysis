
import streamlit as st
from database import add_student, get_all_students, update_student

st.set_page_config(page_title="Add Student", page_icon="🎓")

st.title("🎓 Add New Student")
st.write("Enter student details below.")

with st.form("student_form"):
    name = st.text_input("Student Name")
    roll_no = st.text_input("Roll Number")
    attendance = st.number_input("Attendance (%)", 0, 100, 75)
    marks = st.number_input("Marks (%)", 0, 100, 50)
    study_hours = st.number_input("Study Hours per Day", 0.0, 24.0, 2.0)

    submit = st.form_submit_button("Save Student")

if submit:
    if name.strip() and roll_no.strip():

        # Calculate performance using marks
        if marks >= 75:
            performance = "High"
        elif marks >= 50:
            performance = "Medium"
        else:
            performance = "Low"

        student_data = {
            "name": name.strip(),
            "roll_no": roll_no.strip(),
            "attendance": attendance,
            "marks": marks,
            "study_hours": study_hours,
            "performance": performance
        }

        if add_student(student_data):

            # Update performance of existing students too
            all_students = get_all_students()

            for student in all_students:
                student_marks = float(student["marks"])

                if student_marks >= 75:
                    category = "High"
                elif student_marks >= 50:
                    category = "Medium"
                else:
                    category = "Low"

                update_student(
                    student["roll_no"],
                    {"performance": category}
                )

            st.success("Student data saved successfully!")
            st.info(f"Student Performance: {performance}")

        else:
            st.error("Student could not be saved. Roll Number may already exist.")

    else:
        st.warning("Please enter Student Name and Roll Number.")
