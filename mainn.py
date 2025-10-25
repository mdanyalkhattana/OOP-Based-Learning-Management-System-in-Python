from teacher import Teacher
from student import Student
from assignment import Assignment
from grade import Grade
from record import Record

# ---------- MAIN SYSTEM ----------
class LMS:
    def __init__(self):
        self.teacher = Teacher()
        self.student = Student()
        self.assignment = Assignment()
        self.grade = Grade()
        self.record = Record()

    def teacher_menu(self):
        while True:
            print("\n--- Teacher Section ---")
            print("1. Add Teacher")
            print("2. View Teachers")
            print("3. Update Teacher")
            print("4. Delete Teacher")
            print("5. Back to Main Menu")

            choice = input("Enter your choice: ")

            if choice == "1":
                self.teacher.add_teacher()
            elif choice == "2":
                self.teacher.view_teachers()
            elif choice == "3":
                self.teacher.update_teacher()
            elif choice == "4":
                self.teacher.delete_teacher()
            elif choice == "5":
                break
            else:
                print("Invalid choice! Try again.")

    def student_menu(self):
        while True:
            print("\n--- Student Section ---")
            print("1. Add Student")
            print("2. View Students")
            print("3. Update Student")
            print("4. Delete Student")
            print("5. Back to Main Menu")

            choice = input("Enter your choice: ")

            if choice == "1":
                self.student.add_student()
            elif choice == "2":
                self.student.view_students()
            elif choice == "3":
                self.student.update_student()
            elif choice == "4":
                self.student.delete_student()
            elif choice == "5":
                break
            else:
                print("Invalid choice! Try again.")

    def assignment_menu(self):
        while True:
            print("\n--- Assignment Section ---")
            print("1. Add Assignment")
            print("2. View Assignments")
            print("3. Delete Assignment")
            print("4. Back to Main Menu")

            choice = input("Enter your choice: ")

            if choice == "1":
                self.assignment.add_assignment()
            elif choice == "2":
                self.assignment.view_assignments()
            elif choice == "3":
                self.assignment.delete_assignment()
            elif choice == "4":
                break
            else:
                print("Invalid choice! Try again.")

    def grade_menu(self):
        while True:
            print("\n--- Grades Section ---")
            print("1. Add Grade")
            print("2. View Grades")
            print("3. Delete Grade")
            print("4. Back to Main Menu")

            choice = input("Enter your choice: ")

            if choice == "1":
                self.grade.add_grade()
            elif choice == "2":
                self.grade.view_grades()
            elif choice == "3":
                self.grade.delete_grade()
            elif choice == "4":
                break
            else:
                print("Invalid choice! Try again.")

    def record_menu(self):
        while True:
            print("\n--- Record Management Section ---")
            print("1. Add Record")
            print("2. View Records")
            print("3. Delete Record")
            print("4. Back to Main Menu")

            choice = input("Enter your choice: ")

            if choice == "1":
                self.record.add_record()
            elif choice == "2":
                self.record.view_records()
            elif choice == "3":
                self.record.delete_record()
            elif choice == "4":
                break
            else:
                print("Invalid choice! Try again.")

    def main_menu(self):
        while True:
            print("\n===== Learning Management System =====")
            print("1. Teacher Section")
            print("2. Student Section")
            print("3. Assignment Section")
            print("4. Grades Section")
            print("5. Record Management")
            print("6. Exit")

            choice = input("Enter your choice: ")

            if choice == "1":
                self.teacher_menu()
            elif choice == "2":
                self.student_menu()
            elif choice == "3":
                self.assignment_menu()
            elif choice == "4":
                self.grade_menu()
            elif choice == "5":
                self.record_menu()
            elif choice == "6":
                print("Exiting program... Goodbye!")
                break
            else:
                print("Invalid choice! Try again.")


if __name__ == "__main__":
    system = LMS()
    system.main_menu()
