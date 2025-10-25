# ---------- RECORD CLASS ----------
class Record:
    records = []

    def add_record(self):
        detail = input("Enter record detail: ")
        Record.records.append(detail)
        print("Record added successfully!")

    def view_records(self):
        if not Record.records:
            print("No records available.")
        else:
            print("\n--- Records ---")
            for i, r in enumerate(Record.records):
                print(f"{i+1}. {r}")

    def delete_record(self):
        if not Record.records:
            print("No records to delete.")
            return
        self.view_records()
        index = int(input("Enter record number to delete: ")) - 1
        if 0 <= index < len(Record.records):
            Record.records.pop(index)
            print("Record deleted successfully!")
        else:
            print("Invalid record number.")
