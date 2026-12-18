
import streamlit as st
import pandas as pd
from database import get_all_students, delete_student

st.set_page_config(
    page_title="Private Student Records",
    page_icon="🔐",
    layout="wide"
)

st.title("🔐 Private Student Records")

# Password Protection
correct_password = st.secrets["records_password"]

password = st.text_input(
    "Enter Admin Password",
    type="password"
)

if password == correct_password:

    st.success("Access Granted!")

    students = get_all_students()

    if students:

        # Convert dictionary records into DataFrame
        df = pd.DataFrame(students)

        st.subheader("📋 All Student Records")
        st.metric("Total Students", len(df))

        # Search Student
        search = st.text_input("🔍 Search by Name or Roll Number")

        if search:
            filtered_df = df[
                df["name"].astype(str).str.contains(
                    search, case=False, na=False
                ) |
                df["roll_no"].astype(str).str.contains(
                    search, case=False, na=False
                )
            ]
        else:
            filtered_df = df

        # Display Table
        display_df = filtered_df[
            ["id", "name", "roll_no",
             "attendance", "marks", "performance"]
        ].copy()

        display_df.columns = [
            "ID", "Name", "Roll No",
            "Attendance", "Marks", "Performance"
        ]

        st.dataframe(
            display_df,
            use_container_width=True,
            hide_index=True
        )

        st.divider()

        # Delete Student
        st.subheader("🗑️ Delete Student Record")

        selected_roll_no = st.selectbox(
            "Select Roll Number to Delete",
            df["roll_no"].tolist()
        )

        confirm_delete = st.checkbox(
            "I confirm that I want to delete this student record."
        )

        if st.button("Delete Selected Student", type="primary"):

            if confirm_delete:

                result = delete_student(selected_roll_no)

                if result:
                    st.success("Student record deleted successfully!")
                    st.rerun()
                else:
                    st.error("Student record not found.")

            else:
                st.warning("Please confirm before deleting.")

    else:
        st.info("No student records found.")

elif password:
    st.error("Incorrect Password!")

else:
    st.info("Please enter password to access student records.")
