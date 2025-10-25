# ---------- STUDENT CLASS ----------
class Student:
    students = []

    def add_student(self):
        name = input("Enter student name: ")
        roll = input("Enter roll number: ")
        Student.students.append({"name": name, "roll": roll})
        print("Student added successfully!")

    def view_students(self):
        if not Student.students:
            print("No students available.")
        else:
            print("\n--- List of Students ---")
            for i, s in enumerate(Student.students):
                print(f"{i+1}. {s['name']} - Roll No: {s['roll']}")

    def update_student(self):
        if not Student.students:
            print("No students to update.")
            return
        self.view_students()
        index = int(input("Enter student number to update: ")) - 1
        if 0 <= index < len(Student.students):
            Student.students[index]["name"] = input("Enter new name: ")
            Student.students[index]["roll"] = input("Enter new roll number: ")
            print("Student updated successfully!")
        else:
            print("Invalid student number.")

    def delete_student(self):
        if not Student.students:
            print("No students to delete.")
            return
        self.view_students()
        index = int(input("Enter student number to delete: ")) - 1
        if 0 <= index < len(Student.students):
            Student.students.pop(index)
            print("Student deleted successfully!")
        else:
            print("Invalid student number.")
