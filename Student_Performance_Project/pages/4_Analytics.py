
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from database import get_all_students

st.set_page_config(page_title="Analytics", page_icon="📊")

st.title("📊 Student Performance Analytics")

students = get_all_students()

if students:
    df = pd.DataFrame(students)

    total = len(df)
    avg_marks = df["marks"].mean()
    avg_attendance = df["attendance"].mean()

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Students", total)
    col2.metric("Average Marks", f"{avg_marks:.2f}%")
    col3.metric("Average Attendance", f"{avg_attendance:.2f}%")

    st.subheader("Student Marks Comparison")

    fig, ax = plt.subplots()
    ax.bar(df["name"], df["marks"])
    ax.set_xlabel("Students")
    ax.set_ylabel("Marks (%)")
    ax.set_title("Student Marks Analysis")
    plt.xticks(rotation=45)

    st.pyplot(fig)

else:
    st.info("Please add students to view analytics.")
