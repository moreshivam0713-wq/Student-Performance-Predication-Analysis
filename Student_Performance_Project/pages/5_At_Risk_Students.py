
import streamlit as st
import pandas as pd
from database import get_all_students

st.set_page_config(
    page_title="At-Risk Students",
    page_icon="⚠️"
)

st.title("⚠️ At-Risk Students")
st.write("Identify students who need academic improvement.")

students = get_all_students()

if students:
    at_risk = []

    for student in students:
        marks = student.get("marks", 0)
        attendance = student.get("attendance", 0)

        reasons = []

        if marks < 40:
            reasons.append("Low Marks")

        if attendance < 75:
            reasons.append("Low Attendance")

        if reasons:
            student["Risk Reason"] = ", ".join(reasons)
            at_risk.append(student)

    if at_risk:
        st.error(f"Total At-Risk Students: {len(at_risk)}")

        df = pd.DataFrame(at_risk)

        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )

        st.subheader("Improvement Suggestions")

        for student in at_risk:
            st.warning(
                f"{student.get('name', 'Student')}: "
                f"Improve attendance and academic performance."
            )

    else:
        st.success("No At-Risk Students Found! 🎉")

else:
    st.info("Please add students first.")
