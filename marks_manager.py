# Student Marks Manager
import json
import math


class MarksManager:
    def __init__(self, filename="marks.json"):
        self.records = {}
        self.filename = filename
        self.load()

    def add_student(self, name, marks):
        if not name.strip():
            raise ValueError("Student name cannot be empty.")
        if not marks or any(not math.isfinite(mark) or mark < 0 or mark > 100 for mark in marks):
            raise ValueError("Enter at least one mark between 0 and 100.")
        self.records[name.strip()] = marks

    def average(self, name):
        return sum(self.records[name]) / len(self.records[name])

    def show_students(self):
        if not self.records:
            print("No student records found.")
            return
        for name, marks in self.records.items():
            print(f"{name}: {marks} | Total: {sum(marks):g} | Average: {self.average(name):.2f}")

    def search_student(self, name):
        if name in self.records:
            print("Marks:", self.records[name])
            print(f"Average: {self.average(name):.2f}")
        else:
            print("Student not found.")

    def show_topper(self):
        if not self.records:
            print("No student records found.")
            return
        highest = max(self.average(name) for name in self.records)
        for name in self.records:
            if self.average(name) == highest:
                print(f"Topper: {name} | Average: {highest:.2f}")

    def save(self):
        try:
            with open(self.filename, "w", encoding="utf-8") as file:
                json.dump(self.records, file, indent=4)
            print("Records saved.")
            return True
        except OSError:
            print("Could not save the records.")
            return False

    def load(self):
        try:
            with open(self.filename, "r", encoding="utf-8") as file:
                data = json.load(file)
            if not isinstance(data, dict):
                raise ValueError("Invalid data.")
            for name, marks in data.items():
                if (not isinstance(marks, list) or
                    not marks or
                    any(type(mark) not in (int, float) or not math.isfinite(mark) or not 0 <= mark <= 100 for mark in marks)):
                    raise ValueError("Invalid marks.")
            self.records = data
        except FileNotFoundError:
            pass
        except (ValueError, OSError):
            print("Could not load saved records. Starting with an empty list.")


def main():
    manager = MarksManager()

    while True:
        print("\n--- Student Marks Manager ---")
        print("1. Add or update student")
        print("2. Display all students")
        print("3. Search student and average")
        print("4. Show topper")
        print("5. Save records")
        print("6. Exit")
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            try:
                name = input("Enter student name: ").strip()
                marks = [float(mark) for mark in input("Enter marks separated by commas: ").split(",")]
                manager.add_student(name, marks)
                print("Student added or updated.")
            except ValueError as error:
                print("Invalid input:", error)
        elif choice == "2":
            manager.show_students()
        elif choice == "3":
            manager.search_student(input("Enter student name: ").strip())
        elif choice == "4":
            manager.show_topper()
        elif choice == "5":
            manager.save()
        elif choice == "6":
            if manager.save():
                print("Goodbye!")
                break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
