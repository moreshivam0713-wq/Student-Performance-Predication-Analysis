
import streamlit as st
import pandas as pd
from database import get_all_students

st.set_page_config(
    page_title="Student Reports",
    page_icon="📑"
)

st.title("📑 Student Performance Reports")

students = get_all_students()

if students:
    df = pd.DataFrame(students)

    st.success(f"Total Student Records: {len(df)}")

    st.subheader("Student Performance Report")

    st.dataframe(df, use_container_width=True, hide_index=True)

    st.subheader("Download Reports")

    csv = df.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="📥 Download Student Report (CSV)",
        data=csv,
        file_name="Student_Performance_Report.csv",
        mime="text/csv"
    )

    st.subheader("Performance Summary")

    col1, col2 = st.columns(2)

    col1.metric("Average Marks", f"{df['marks'].mean():.2f}%")
    col2.metric("Average Attendance", f"{df['attendance'].mean():.2f}%")

else:
    st.info("No student records available. Please add students first.")
