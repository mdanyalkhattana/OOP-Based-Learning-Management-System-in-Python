# ---------- ASSIGNMENT CLASS ----------
class Assignment:
    assignments = []

    def add_assignment(self):
        title = input("Enter assignment title: ")
        desc = input("Enter description: ")
        Assignment.assignments.append({"title": title, "desc": desc})
        print("Assignment added successfully!")

    def view_assignments(self):
        if not Assignment.assignments:
            print("No assignments available.")
        else:
            print("\n--- List of Assignments ---")
            for i, a in enumerate(Assignment.assignments):
                print(f"{i+1}. {a['title']} - {a['desc']}")

    def delete_assignment(self):
        if not Assignment.assignments:
            print("No assignments to delete.")
            return
        self.view_assignments()
        index = int(input("Enter assignment number to delete: ")) - 1
        if 0 <= index < len(Assignment.assignments):
            Assignment.assignments.pop(index)
            print("Assignment deleted successfully!")
        else:
            print("Invalid assignment number.")
