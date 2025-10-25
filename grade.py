# ---------- GRADES CLASS ----------
class Grade:
    grades = []

    def add_grade(self):
        name = input("Enter student name: ")
        grade = input("Enter grade: ")
        Grade.grades.append({"name": name, "grade": grade})
        print("Grade added successfully!")

    def view_grades(self):
        if not Grade.grades:
            print("No grades available.")
        else:
            print("\n--- List of Grades ---")
            for i, g in enumerate(Grade.grades):
                print(f"{i+1}. {g['name']} - Grade: {g['grade']}")

    def delete_grade(self):
        if not Grade.grades:
            print("No grades to delete.")
            return
        self.view_grades()
        index = int(input("Enter grade number to delete: ")) - 1
        if 0 <= index < len(Grade.grades):
            Grade.grades.pop(index)
            print("Grade deleted successfully!")
        else:
            print("Invalid grade number.")
