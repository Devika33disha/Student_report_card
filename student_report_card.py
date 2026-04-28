class Student:
    def __init__(self, name, roll_no):
        self.name = name
        self.roll_no = roll_no
        self.marks = {}

    def add_mark(self, subject, mark):
        if not isinstance(mark, (int, float)):
            raise ValueError(f"Invalid mark for {subject}: must be a number.")
        if mark < 0 or mark > 100:
            raise ValueError(f"Invalid mark for {subject}: must be between 0 and 100.")
        self.marks[subject] = mark

    def calculate_total(self):
        return sum(self.marks.values())

    def calculate_percentage(self):
        if len(self.marks) == 0:
            return 0
        return self.calculate_total() / len(self.marks)

    def calculate_grade(self):
        percentage = self.calculate_percentage()

        if percentage >= 90:
            return "A+"
        elif percentage >= 75:
            return "A"
        elif percentage >= 60:
            return "B"
        elif percentage >= 40:
            return "C"
        else:
            return "Fail"

    def display_report_card(self):
        print("\n----- Student Report Card -----")
        print(f"Name       : {self.name}")
        print(f"Roll No    : {self.roll_no}")
        print("\nMarks:")
        for subject, mark in self.marks.items():
            print(f"{subject:<10}: {mark}")
        print(f"\nTotal Marks : {self.calculate_total()}")
        print(f"Percentage  : {self.calculate_percentage():.2f}%")
        print(f"Grade       : {self.calculate_grade()}")


def get_valid_text(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Invalid input! This field cannot be empty.")


def get_valid_mark(subject):
    while True:
        try:
            mark = float(input(f"Enter marks for {subject} (0-100): "))
            if 0 <= mark <= 100:
                return mark
            else:
                print("Invalid input! Marks must be between 0 and 100.")
        except ValueError:
            print("Invalid input! Please enter a numeric value.")


print("=== Student Report Card System ===")

name = get_valid_text("Enter student name: ")
roll_no = get_valid_text("Enter roll number: ")

student = Student(name, roll_no)

subjects = ["Math", "Chemistry", "English", "Computer", "Physics"]

for subject in subjects:
    mark = get_valid_mark(subject)
    student.add_mark(subject, mark)

student.display_report_card()