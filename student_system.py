import sqlite3

class StudentManagementSystem:
    def __init__(self):
        self.conn = sqlite3.connect("students.db")
        self.cursor = self.conn.cursor()
        self.create_table()

    def create_table(self):
        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            age INTEGER,
            course TEXT
        )
        """)
        self.conn.commit()

    # CREATE
    def add_student(self):
        name = input("Enter Name: ")
        age = int(input("Enter Age: "))
        course = input("Enter Course: ")

        self.cursor.execute("INSERT INTO students (name, age, course) VALUES (?, ?, ?)", (name, age, course))
        self.conn.commit()
        print("✅ Student added successfully!")

    # READ
    def view_students(self):
        self.cursor.execute("SELECT * FROM students")
        records = self.cursor.fetchall()

        if not records:
            print("No students found.")
        else:
            print("\n--- Student Records ---")
            for row in records:
                print(f"ID: {row[0]}, Name: {row[1]}, Age: {row[2]}, Course: {row[3]}")

    # UPDATE
    def update_student(self):
        student_id = int(input("Enter Student ID to update: "))
        name = input("Enter New Name: ")
        age = int(input("Enter New Age: "))
        course = input("Enter New Course: ")

        self.cursor.execute("""
        UPDATE students 
        SET name=?, age=?, course=? 
        WHERE id=?
        """, (name, age, course, student_id))

        self.conn.commit()
        print("✅ Student updated successfully!")

    # DELETE
    def delete_student(self):
        student_id = int(input("Enter Student ID to delete: "))

        self.cursor.execute("DELETE FROM students WHERE id=?", (student_id,))
        self.conn.commit()
        print("✅ Student deleted successfully!")

    def menu(self):
        while True:
            print("\n===== Student Management System =====")
            print("1. Add Student")
            print("2. View Students")
            print("3. Update Student")
            print("4. Delete Student")
            print("5. Exit")

            choice = input("Enter your choice: ")

            if choice == '1':
                self.add_student()
            elif choice == '2':
                self.view_students()
            elif choice == '3':
                self.update_student()
            elif choice == '4':
                self.delete_student()
            elif choice == '5':
                print("Exiting... 👋")
                break
            else:
                print("❌ Invalid choice, try again!")

# Run the system
if __name__ == "__main__":
    system = StudentManagementSystem()
    system.menu()