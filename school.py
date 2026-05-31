import sqlite3


class SchoolManager:
    def __init__(self):
        self.db = "school.db"

    def add_student(self, name, student_id, grade):
        conn = sqlite3.connect(self.db)
        cursor = conn.cursor()

        cursor.execute(
            "INSERT INTO students (id, name, grade) VALUES (?, ?, ?)",
            (student_id, name, grade)
        )

        conn.commit()
        conn.close()

    def get_students(self):
        conn = sqlite3.connect(self.db)
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM students")
        rows = cursor.fetchall()

        conn.close()
        return rows

    def delete_student(self, student_id):
        conn = sqlite3.connect(self.db)
        cursor = conn.cursor()

        cursor.execute(
            "DELETE FROM students WHERE id = ?",
            (student_id,)
        )

        conn.commit()
        conn.close()

    def update_student(self, student_id, new_name):
        conn = sqlite3.connect(self.db)
        cursor = conn.cursor()

        cursor.execute(
            """
            UPDATE students
            SET name = ?
            WHERE id = ?
            """,
            (new_name, student_id)
        )

        conn.commit()
        conn.close()

    def search_students(self, keyword):
        conn = sqlite3.connect(self.db)
        cursor = conn.cursor()

        cursor.execute(
            """
            SELECT * FROM students
            WHERE name LIKE ?
            """,
            ('%' + keyword + '%',)
        )

        rows = cursor.fetchall()

        conn.close()
        return rows