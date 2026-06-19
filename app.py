import os
from dotenv import load_dotenv
from flask import Flask, render_template, request, redirect, session
from werkzeug.security import check_password_hash, generate_password_hash
from school import SchoolManager

# Load variables from the .env file
load_dotenv()

app = Flask(__name__)

# Access configuration from environment variables
app.secret_key = os.getenv("SECRET_KEY")
ADMIN_USERNAME = os.getenv("ADMIN_USERNAME")
# Hash the password loaded from the environment
ADMIN_PASSWORD_HASH = generate_password_hash(os.getenv("ADMIN_PASSWORD"))

manager = SchoolManager()

# ---------------- LOGIN ----------------
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        if username == ADMIN_USERNAME and check_password_hash(ADMIN_PASSWORD_HASH, password):
            session["logged_in"] = True
            return redirect("/")
        else:
            return "Wrong username or password"

    return render_template("login.html")


# ---------------- LOGOUT ----------------
@app.route("/logout")
def logout():
    session.clear()
    return redirect("/login")


# ---------------- HOME ----------------
@app.route("/")
def home():
    if not session.get("logged_in"):
        return redirect("/login")

    students = manager.get_students()
    total_students = len(students)

    return render_template("index.html", total_students=total_students)


# ---------------- STUDENTS ----------------
@app.route("/students")
def show_students():
    if not session.get("logged_in"):
        return redirect("/login")

    return render_template("students.html", students=manager.get_students())


# ---------------- ADD ----------------
@app.route("/add", methods=["GET", "POST"])
def add_student():
    if not session.get("logged_in"):
        return redirect("/login")

    if request.method == "POST":
        name = request.form["name"]
        student_id = int(request.form["id"])
        grade = float(request.form["grade"])

        manager.add_student(name, student_id, grade)

        return redirect("/students")

    return render_template("add.html")


# ---------------- DELETE ----------------
@app.route("/delete/<int:student_id>")
def delete_student(student_id):
    if not session.get("logged_in"):
        return redirect("/login")

    manager.delete_student(student_id)
    return redirect("/students")


# ---------------- EDIT ----------------
@app.route("/edit/<int:student_id>", methods=["GET", "POST"])
def edit_student(student_id):
    if not session.get("logged_in"):
        return redirect("/login")

    students = manager.get_students()
    student = None

    for s in students:
        if s[0] == student_id:
            student = s

    if request.method == "POST":
        new_name = request.form["name"]

        manager.update_student(student_id, new_name)

        return redirect("/students")

    return render_template("edit.html", student=student)


# ---------------- SEARCH ----------------
@app.route("/search", methods=["GET"])
def search():
    if not session.get("logged_in"):
        return redirect("/login")

    keyword = request.args.get("q", "")

    if keyword:
        students = manager.search_students(keyword)
    else:
        students = manager.get_students()

    return render_template("students.html", students=students)


if __name__ == "__main__":
    app.run(debug=True)
