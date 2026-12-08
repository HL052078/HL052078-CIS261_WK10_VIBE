#Hanah Lewis
#CIS261
#WK10 VIBE Coding


"""Student Grade Calculator.

Data structure: Option B, a Student class.
"""

import math
import os


DATA_FILE = "student_grades.txt"
EXIT_REQUESTED = object()


class Student:
    """Store a student's identity and three test scores."""

    def __init__(self, name, student_id, test1, test2, test3):
        self.name = name
        self.student_id = student_id
        self.test1 = test1
        self.test2 = test2
        self.test3 = test3

    @property
    def average(self):
        return (self.test1 + self.test2 + self.test3) / 3

    @property
    def grade(self):
        if self.average >= 90:
            return "A"
        if self.average >= 80:
            return "B"
        if self.average >= 70:
            return "C"
        if self.average >= 60:
            return "D"
        return "F"


def prompt(message):
    """Read input, allowing ESC (followed by Enter) to exit from any prompt."""
    value = input(message).strip()
    if value.lower() in {"\x1b", "esc"}:
        return EXIT_REQUESTED
    return value


def read_score(test_label):
    while True:
        value = prompt(f"Enter {test_label} score (0-100): ")
        if value is EXIT_REQUESTED:
            return EXIT_REQUESTED
        try:
            score = float(value)
        except ValueError:
            print("Please enter a valid number.")
            continue
        if 0 <= score <= 100:
            return score
        print("Scores must be between 0 and 100.")


def add_student(students):
    print("\nAdd a student (press ESC, then Enter, to exit).")
    name = prompt("Student name: ")
    if name is EXIT_REQUESTED:
        return EXIT_REQUESTED
    student_id = prompt("Student ID: ")
    if student_id is EXIT_REQUESTED:
        return EXIT_REQUESTED
    if not name or not student_id:
        print("Name and ID cannot be empty.")
        return
    if "|" in name or "|" in student_id:
        print("Name and ID cannot contain the | character.")
        return

    scores = []
    for test_number in range(1, 4):
        score = read_score(f"Test {test_number}")
        if score is EXIT_REQUESTED:
            return EXIT_REQUESTED
        scores.append(score)

    student = Student(name, student_id, *scores)
    students.append(student)
    print(
        f"Added {student.name}. Average: {student.average:.2f}, "
        f"Grade: {student.grade}"
    )


def display_students(students):
    if not students:
        print("\nNo student records to display.")
        return

    print("\n" + "-" * 92)
    print(
        f"{'Name':<22} {'Student ID':<15} {'Test 1':>8} {'Test 2':>8} "
        f"{'Test 3':>8} {'Average':>9} {'Grade':>7}"
    )
    print("-" * 92)
    for student in students:
        print(
            f"{student.name:<22.22} {student.student_id:<15.15} "
            f"{student.test1:>8.2f} {student.test2:>8.2f} "
            f"{student.test3:>8.2f} {student.average:>9.2f} "
            f"{student.grade:>7}"
        )
    print("-" * 92)


def display_statistics(students):
    if not students:
        print("\nClass statistics are unavailable: no student records.")
        return

    highest = max(students, key=lambda student: student.average)
    lowest = min(students, key=lambda student: student.average)
    class_average = sum(student.average for student in students) / len(students)
    print("\nClass Statistics")
    print(f"Highest average: {highest.average:.2f} ({highest.name})")
    print(f"Lowest average:  {lowest.average:.2f} ({lowest.name})")
    print(f"Class average:   {class_average:.2f}")


def search_student(students):
    name = prompt("\nEnter the student's name to search for: ")
    if name is EXIT_REQUESTED:
        return EXIT_REQUESTED
    if not name:
        print("Please enter a name to search for.")
        return
    matches = [
        student for student in students
        if name.casefold() in student.name.casefold()
    ]
    if not matches:
        print(f"No students found matching '{name}'.")
        return
    print(f"Found {len(matches)} matching student(s):")
    display_students(matches)


def save_students(students, filename=DATA_FILE):
    try:
        with open(filename, "w", encoding="utf-8") as file:
            for student in students:
                file.write(
                    f"{student.name}|{student.student_id}|"
                    f"{student.test1:.2f}|{student.test2:.2f}|"
                    f"{student.test3:.2f}|{student.average:.2f}|"
                    f"{student.grade}\n"
                )
    except OSError as error:
        print(f"Error saving student records: {error}")
        return False
    print(f"Saved {len(students)} student record(s) to {filename}.")
    return True


def load_students(filename=DATA_FILE):
    students = []
    if not os.path.exists(filename):
        return students

    try:
        with open(filename, "r", encoding="utf-8") as file:
            for line_number, line in enumerate(file, start=1):
                fields = line.rstrip("\n").split("|")
                if len(fields) != 7:
                    print(f"Skipping invalid record on line {line_number}.")
                    continue
                name, student_id = fields[:2]
                try:
                    scores = [float(value) for value in fields[2:5]]
                except ValueError:
                    print(f"Skipping invalid scores on line {line_number}.")
                    continue
                if (
                    not name
                    or not student_id
                    or any(
                        not math.isfinite(score) or score < 0 or score > 100
                        for score in scores
                    )
                ):
                    print(f"Skipping invalid record on line {line_number}.")
                    continue
                students.append(Student(name, student_id, *scores))
    except (OSError, UnicodeError) as error:
        print(f"Error loading student records: {error}")
        return []

    print(f"Loaded {len(students)} student record(s) from {filename}.")
    return students


def main():
    students = load_students()
    print("Student Grade Calculator")

    while True:
        print(
            "\n1. Add student\n"
            "2. Display all students\n"
            "3. Display class statistics\n"
            "4. Search by name\n"
            "Press ESC then Enter to save and exit"
        )
        choice = prompt("Choose an option: ")
        if choice is EXIT_REQUESTED:
            break
        if choice == "1":
            result = add_student(students)
            if result is EXIT_REQUESTED:
                break
            save_students(students)
        elif choice == "2":
            display_students(students)
        elif choice == "3":
            display_statistics(students)
        elif choice == "4":
            if search_student(students) is EXIT_REQUESTED:
                break
        else:
            print("Invalid option. Choose 1, 2, 3, or 4.")

    save_students(students)
    print("Student Grade Calculator closed.")


if __name__ == "__main__":
    main()
