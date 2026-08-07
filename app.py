from flask import Flask, render_template, request
import sqlite3

app = Flask(__name__)


def get_db_connection():
    connection = sqlite3.connect("database/attendance.db")
    return connection


def create_table():
    connection = get_db_connection()

    connection.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            email TEXT,
            password TEXT
        )
    """)

    connection.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            roll_no TEXT,
            department TEXT,
            email TEXT
        )
    """)

    connection.execute("""
        CREATE TABLE IF NOT EXISTS attendance (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id INTEGER,
            date TEXT,
            status TEXT
        )
    """)

    connection.commit()
    connection.close()


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        name = request.form["name"]
        email = request.form["email"]
        password = request.form["password"]

        connection = get_db_connection()

        connection.execute(
            "INSERT INTO users(name, email, password) VALUES (?, ?, ?)",
            (name, email, password)
        )

        connection.commit()
        connection.close()

        return "Registration Successful"

    return render_template("register.html")


@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form["email"]
        password = request.form["password"]

        connection = get_db_connection()

        user = connection.execute(
            "SELECT * FROM users WHERE email=? AND password=?",
            (email, password)
        ).fetchone()

        connection.close()

        if user:
            return render_template("dashboard.html")

        else:
            return "Invalid Email or Password"

    return render_template("login.html")


@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")


@app.route("/add_student", methods=["GET", "POST"])
def add_student():

    if request.method == "POST":

        name = request.form["name"]
        roll_no = request.form["roll_no"]
        department = request.form["department"]
        email = request.form["email"]

        connection = get_db_connection()

        connection.execute(
            "INSERT INTO students(name, roll_no, department, email) VALUES (?, ?, ?, ?)",
            (name, roll_no, department, email)
        )

        connection.commit()
        connection.close()

        return "Student Added Successfully"

    return render_template("add_student.html")


@app.route("/view_students")
def view_students():

    connection = get_db_connection()

    students = connection.execute(
        "SELECT * FROM students"
    ).fetchall()

    connection.close()

    return render_template(
        "view_students.html",
        students=students
    )


@app.route("/mark_attendance", methods=["GET", "POST"])
def mark_attendance():

    connection = get_db_connection()

    if request.method == "POST":

        student_id = request.form["student_id"]
        status = request.form["status"]

        date = "2026-08-08"

        connection.execute(
            "INSERT INTO attendance(student_id, date, status) VALUES (?, ?, ?)",
            (student_id, date, status)
        )

        connection.commit()
        connection.close()

        return "Attendance Saved Successfully"

    students = connection.execute(
        "SELECT * FROM students"
    ).fetchall()

    connection.close()

    return render_template(
        "mark_attendance.html",
        students=students
    )


@app.route("/attendance_report")
def attendance_report():

    connection = get_db_connection()

    attendance = connection.execute("""
        SELECT
            students.name,
            students.roll_no,
            attendance.date,
            attendance.status
        FROM attendance
        JOIN students
        ON students.id = attendance.student_id
    """).fetchall()

    connection.close()

    return render_template(
        "attendance_report.html",
        attendance=attendance
    )


@app.route("/logout")
def logout():
    return render_template("login.html")


create_table()


if __name__ == "__main__":
    app.run(debug=True)