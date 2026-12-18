
import streamlit as st
import pandas as pd
from database import get_all_students

# ==================================================
# PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="Student Performance Analytics",
    page_icon="🎓",
    layout="wide"
)

# ==================================================
# BLACK DARK THEME
# ==================================================

st.markdown("""
<style>

.stApp {
    background: #080b14 !important;
    color: #ffffff !important;
}

.block-container {
    padding-top: 1.5rem;
    padding-bottom: 2rem;
    max-width: 1500px;
}

.stApp h1, .stApp h2, .stApp h3 {
    color: #ffffff !important;
    font-weight: 800 !important;
}

.stApp p, .stApp label, .stApp li {
    color: #cbd5e1 !important;
}

div[data-testid="stMetric"] {
    background: linear-gradient(135deg, #111c35, #172554) !important;
    padding: 22px !important;
    border-radius: 16px !important;
    border: 1px solid #2563eb !important;
    box-shadow: 0 5px 18px rgba(0,0,0,0.4);
}

div[data-testid="stMetricLabel"] {
    color: #bfdbfe !important;
}

div[data-testid="stMetricValue"] {
    color: #38bdf8 !important;
    font-weight: 800 !important;
}

.stTextInput input {
    background: #111827 !important;
    color: white !important;
    border: 1px solid #475569 !important;
}

div[data-testid="stDataFrame"] {
    background: #111827 !important;
    border: 1px solid #334155;
    border-radius: 12px;
}

.stButton button {
    background: #2563eb !important;
    color: white !important;
    border-radius: 9px !important;
    border: none !important;
}

div[data-testid="stAlert"] {
    background: #111c35 !important;
    color: white !important;
    border-radius: 10px;
}

hr {
    border-color: #334155 !important;
}

section[data-testid="stSidebar"] {
    background: #0f172a !important;
}

.stCaption {
    color: #94a3b8 !important;
}

</style>
""", unsafe_allow_html=True)


# ==================================================
# HEADER
# ==================================================

st.title("🎓 Student Performance Analytics")

st.markdown(
    "### Student Performance Prediction and Analytics System"
)

st.caption("Academic Dashboard | MCA Project 2026–27")

st.divider()


# ==================================================
# DATABASE
# ==================================================

try:
    records = get_all_students()
    df = pd.DataFrame(records if records else [])

except Exception as e:
    st.error(f"Database Error: {e}")
    df = pd.DataFrame()


# ==================================================
# DATA PROCESSING
# ==================================================

def numeric_column(data, possible_names):

    for column in possible_names:
        if column in data.columns:
            return pd.to_numeric(
                data[column],
                errors="coerce"
            ).fillna(0)

    return pd.Series(0, index=data.index)


if not df.empty:

    # Student Name
    if "name" in df.columns:
        df["Student"] = (
            df["name"].fillna("Unknown").astype(str).str.strip()
        )
    else:
        df["Student"] = [
            f"Student {i+1}" for i in range(len(df))
        ]

    # Marks
    if "marks" in df.columns:
        df["Marks"] = numeric_column(df, ["marks"])

    elif all(c in df.columns for c in [
        "subject1_marks",
        "subject2_marks",
        "subject3_marks"
    ]):
        df["Marks"] = (
            numeric_column(df, ["subject1_marks"])
            + numeric_column(df, ["subject2_marks"])
            + numeric_column(df, ["subject3_marks"])
        ) / 3

    else:
        df["Marks"] = numeric_column(
            df, ["average_marks", "total_marks", "score"]
        )

    # Attendance
    df["Attendance"] = numeric_column(
        df, ["attendance", "attendance_percentage"]
    )

    # Performance based on marks
    df["Performance"] = df["Marks"].apply(
        lambda marks:
        "High" if marks >= 75
        else "Medium" if marks >= 50
        else "Low"
    )


# ==================================================
# DASHBOARD OVERVIEW
# ==================================================

st.subheader("📊 Dashboard Overview")

total_students = len(df)

if total_students > 0:

    average_marks = df["Marks"].mean()

    high = (df["Performance"] == "High").sum()
    medium = (df["Performance"] == "Medium").sum()
    low = (df["Performance"] == "Low").sum()

    average_attendance = df["Attendance"].mean()

else:
    average_marks = 0
    average_attendance = 0
    high = medium = low = 0


c1, c2, c3, c4 = st.columns(4)

with c1:
    st.metric("👨‍🎓 Total Students", total_students)

with c2:
    st.metric("📈 Average Marks", f"{average_marks:.1f}%")

with c3:
    st.metric("🏆 High Performance", int(high))

with c4:
    st.metric("⚠️ Low Performance", int(low))


st.divider()


# ==================================================
# PERFORMANCE ANALYTICS
# ==================================================

# ==================================================
# PERFORMANCE ANALYTICS - LINE GRAPHS
# ==================================================

st.subheader("📈 Performance Analytics")

if total_students > 0:

    chart1, chart2 = st.columns(2, gap="medium")

    with chart1:

        st.markdown("### 📚 Student Marks")

        marks_chart = df[["Student", "Marks"]].copy()
        marks_chart = marks_chart.set_index("Student")

        st.line_chart(
            marks_chart,
            color="#38bdf8",
            height=280
        )

    with chart2:

        st.markdown("### 📅 Student Attendance")

        attendance_chart = df[["Student", "Attendance"]].copy()
        attendance_chart = attendance_chart.set_index("Student")

        st.line_chart(
            attendance_chart,
            color="#22c55e",
            height=280
        )

else:
    st.info("No student data available.")

st.divider()


# ==================================================
# PERFORMANCE SUMMARY
# ==================================================

st.subheader("🏅 Performance Summary")

p1, p2, p3 = st.columns(3)

with p1:
    st.metric("🟢 High Performance", int(high))

with p2:
    st.metric("🟡 Medium Performance", int(medium))

with p3:
    st.metric("🔴 Low Performance", int(low))


st.divider()


# ==================================================
# RECENT STUDENT RECORDS
# ==================================================

st.subheader("👨‍🎓 Recent Student Records")

if total_students > 0:

    display_columns = ["Student"]

    if "roll_no" in df.columns:
        display_columns.append("roll_no")

    display_columns.extend([
        "Marks",
        "Attendance",
        "Performance"
    ])

    recent_records = df[
        display_columns
    ].head(10).copy()

    recent_records.columns = [
        "Student Name"
        if column == "Student"
        else "Roll Number"
        if column == "roll_no"
        else column
        for column in recent_records.columns
    ]

    st.dataframe(
        recent_records,
        use_container_width=True,
        hide_index=True
    )

else:
    st.info("No student records found. Add your first student.")


st.divider()


# ==================================================
# STUDENT DATA PRIVACY
# ==================================================

st.subheader("🔐 Student Data Privacy")

st.info("""
Student information is maintained for academic analysis.

• Student records are used for performance monitoring.
• Academic data helps identify students needing support.
• Only authorized users should access student information.
""")


# ==================================================
# FOOTER
# ==================================================

st.caption(
    "Student Performance Prediction & Analytics | MCA Project 2026–27"
)
