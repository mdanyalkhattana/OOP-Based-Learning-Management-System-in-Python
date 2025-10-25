class Teacher:
    def __init__(self):
        self.teachers = []

    def add_teacher(self):
        name = input("Enter teacher name: ")
        subject = input("Enter subject: ")
        self.teachers.append({"name": name, "subject": subject})
        print("Teacher added successfully!")

    def view_teachers(self):
        if not self.teachers:
            print("No teachers found.")
        else:
            print("\n--- Teacher List ---")
            for i, t in enumerate(self.teachers, 1):
                print(f"{i}. Name: {t['name']}, Subject: {t['subject']}")

    def update_teacher(self):
        self.view_teachers()
        if not self.teachers:
            return

        try:
            index = int(input("Enter teacher number to update: ")) - 1
            if 0 <= index < len(self.teachers):
                new_name = input("Enter new name: ")
                new_subject = input("Enter new subject: ")
                self.teachers[index] = {"name": new_name, "subject": new_subject}
                print("Teacher updated successfully!")
            else:
                print("Invalid teacher number.")
        except ValueError:
            print("Please enter a valid number!")

    def delete_teacher(self):
        self.view_teachers()
        if not self.teachers:
            return
        index = int(input("Enter teacher number to delete: ")) - 1
        if 0 <= index < len(self.teachers):
            self.teachers.pop(index)
            print("Teacher deleted successfully!")
        else:
            print("Invalid teacher number.")
