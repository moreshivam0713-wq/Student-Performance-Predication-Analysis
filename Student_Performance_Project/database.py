#main data basee    
import sqlite3

DB_NAME = "student_performance.db"


# DATABASE CONNECTION
def get_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn


# CREATE TABLE
def create_table():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            roll_no TEXT UNIQUE NOT NULL,
            marks REAL DEFAULT 0,
            attendance REAL DEFAULT 0,
            study_hours REAL DEFAULT 0,
            performance TEXT DEFAULT 'Low'
        )
    """)

    conn.commit()
    conn.close()


# ADD STUDENT
def add_student(student_data):
    try:
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO students
            (name, roll_no, marks, attendance, study_hours, performance)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (
            student_data["name"],
            str(student_data["roll_no"]),
            float(student_data["marks"]),
            float(student_data["attendance"]),
            float(student_data["study_hours"]),
            student_data.get("performance", "Low")
        ))

        conn.commit()
        conn.close()
        return True

    except sqlite3.Error as e:
        print("Add Student Error:", e)
        return False


# GET ALL STUDENTS
def get_all_students():
    try:
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM students ORDER BY id DESC")
        records = [dict(row) for row in cursor.fetchall()]

        conn.close()
        return records

    except sqlite3.Error as e:
        print("Fetch Error:", e)
        return []


# GET ONE STUDENT
def get_student(roll_no):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM students WHERE roll_no = ?",
        (str(roll_no),)
    )

    record = cursor.fetchone()
    conn.close()

    return dict(record) if record else None


# DELETE STUDENT
def delete_student(roll_no):
    try:
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute(
            "DELETE FROM students WHERE roll_no = ?",
            (str(roll_no),)
        )

        deleted = cursor.rowcount > 0
        conn.commit()
        conn.close()

        return deleted

    except sqlite3.Error as e:
        print("Delete Error:", e)
        return False


# UPDATE STUDENT
def update_student(roll_no, updated_data):
    try:
        conn = get_connection()
        cursor = conn.cursor()

        allowed = [
            "name", "marks", "attendance",
            "study_hours", "performance"
        ]

        fields = [
            key for key in updated_data if key in allowed
        ]

        if not fields:
            conn.close()
            return False

        values = [updated_data[key] for key in fields]
        assignments = ", ".join(
            f"{key} = ?" for key in fields
        )

        cursor.execute(
            f"UPDATE students SET {assignments} WHERE roll_no = ?",
            values + [str(roll_no)]
        )

        updated = cursor.rowcount > 0
        conn.commit()
        conn.close()

        return updated

    except sqlite3.Error as e:
        print("Update Error:", e)
        return False


# INITIALIZE DATABASE
create_table()
