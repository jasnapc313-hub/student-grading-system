import sqlite3

# ---------------- DATABASE SETUP ----------------
conn = sqlite3.connect("grading_system.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE,
    password TEXT,
    role TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    username TEXT UNIQUE
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS grades (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    student_username TEXT,
    subject TEXT,
    marks INTEGER
)
""")

conn.commit()

# ---------------- REGISTER ----------------
def register():
    username = input("Enter username: ")
    password = input("Enter password: ")
    role = input("Role (teacher/student): ").lower()

    try:
        cursor.execute("INSERT INTO users (username, password, role) VALUES (?, ?, ?)",
                       (username, password, role))
        conn.commit()
        print("Registration successful!\n")
    except:
        print("Username already exists!\n")

# ---------------- LOGIN ----------------
def login():
    username = input("Username: ")
    password = input("Password: ")

    cursor.execute("SELECT role FROM users WHERE username=? AND password=?",
                   (username, password))
    result = cursor.fetchone()

    if result:
        print("Login successful!\n")
        return result[0], username
    else:
        print("Invalid login!\n")
        return None, None

# ---------------- TEACHER FUNCTIONS ----------------
def add_student():
    name = input("Student name: ")
    username = input("Student username: ")

    try:
        cursor.execute("INSERT INTO students (name, username) VALUES (?, ?)",
                       (name, username))
        conn.commit()
        print("Student added successfully!\n")
    except:
        print("Student username already exists!\n")

def add_grade():
    username = input("Student username: ")
    subject = input("Subject: ")
    marks = int(input("Marks: "))

    cursor.execute("INSERT INTO grades (student_username, subject, marks) VALUES (?, ?, ?)",
                   (username, subject, marks))
    conn.commit()
    print("Grade added successfully!\n")

def view_all_students():
    cursor.execute("""
    SELECT students.name, grades.subject, grades.marks
    FROM students
    LEFT JOIN grades ON students.username = grades.student_username
    """)
    records = cursor.fetchall()

    print("\n--- Student Grades ---")
    for r in records:
        print(f"Name: {r[0]}, Subject: {r[1]}, Marks: {r[2]}")
    print()

def teacher_menu():
    while True:
        print("1. Add Student")
        print("2. Add Grade")
        print("3. View All Students")
        print("4. Logout")

        choice = input("Enter choice: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            add_grade()
        elif choice == "3":
            view_all_students()
        elif choice == "4":
            break
        else:
            print("Invalid choice!\n")

# ---------------- STUDENT FUNCTIONS ----------------
def view_my_grades(username):
    cursor.execute("SELECT subject, marks FROM grades WHERE student_username=?",
                   (username,))
    records = cursor.fetchall()

    print("\n--- My Grades ---")
    for r in records:
        print(f"Subject: {r[0]}, Marks: {r[1]}")
    print()

def student_menu(username):
    while True:
        print("1. View My Grades")
        print("2. Logout")

        choice = input("Enter choice: ")

        if choice == "1":
            view_my_grades(username)
        elif choice == "2":
            break
        else:
            print("Invalid choice!\n")

# ---------------- MAIN PROGRAM ----------------
while True:
    print("=== STUDENT GRADING SYSTEM ===")
    print("1. Register")
    print("2. Login")
    print("3. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        register()
    elif choice == "2":
        role, username = login()
        if role == "teacher":
            teacher_menu()
        elif role == "student":
            student_menu(username)
    elif choice == "3":
        print("Goodbye!")
        break
    else:
        print("Invalid choice!\n")

conn.close()