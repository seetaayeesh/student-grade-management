"""Practice managing grades and calculating unit-weighted averages."""

import sys


PROBATION_LIMIT = 12
MENU = """
1. Add a student
2. View all students and courses
3. Rank students by GPA
4. Show highest GPA
5. Show lowest GPA
6. Show students with GPA below 12
7. Search by last name
8. Exit
"""


def read_line(prompt):
    while True:
        print(prompt, end="", flush=True)
        line = sys.stdin.buffer.readline()
        if not line:
            raise EOFError
        try:
            return line.decode(sys.stdin.encoding or "utf-8").strip()
        except UnicodeDecodeError:
            print("Invalid text encoding. Please enter the line again.")


def read_value(prompt, convert, is_valid, error):
    while True:
        try:
            value = convert(read_line(prompt))
        except ValueError:
            pass
        else:
            if is_valid(value):
                return value
        print(error)


def read_name(prompt):
    return read_value(prompt, str, bool, "This field cannot be empty.")


def add_student(students):
    first = read_name("First name: ")
    last = read_name("Last name: ")
    courses = []

    while True:
        name = read_name("Course name: ")
        units = read_value("Course units: ", int, lambda value: value >= 1,
                           "Enter a whole number of at least 1.")
        grade = read_value("Grade (0-20): ", float, lambda value: 0 <= value <= 20,
                           "Enter a grade between 0 and 20.")
        courses.append((name, units, grade))
        if read_line("Add another course? (y/n): ").lower() not in ("y", "yes"):
            break

    # Each course contributes in proportion to its number of units.
    total_units = sum(units for _, units, _ in courses)
    weighted_total = sum(units * grade for _, units, grade in courses)
    students.append({"first": first, "last": last, "courses": courses,
                     "gpa": weighted_total / total_units})
    print(f"Added {first} {last}.")


def show_students(students, show_courses=False):
    if not students:
        print("No matching students.")
        return

    for student in students:
        print(f"{student['first']} {student['last']} — GPA: {student['gpa']:.2f}")
        if show_courses:
            for name, units, grade in student["courses"]:
                label = "unit" if units == 1 else "units"
                print(f"  {name}: {grade:g} ({units} {label})")


def report(students, choice):
    if not students:
        print("No students have been registered.")
    elif choice == "2":
        print("All students")
        show_students(students, show_courses=True)
    elif choice == "3":
        print("Students by GPA")
        # Compare names when two students have the same GPA.
        ranked = sorted(students, key=lambda student: (
            -student["gpa"], student["last"].casefold(), student["first"].casefold()
        ))
        show_students(ranked)
    elif choice in ("4", "5"):
        pick_gpa = max if choice == "4" else min
        gpa = pick_gpa(student["gpa"] for student in students)
        print("Highest GPA" if choice == "4" else "Lowest GPA")
        show_students([student for student in students if student["gpa"] == gpa])
    elif choice == "6":
        print(f"GPA below {PROBATION_LIMIT}")
        show_students([student for student in students if student["gpa"] < PROBATION_LIMIT])
    elif choice == "7":
        name = read_name("Last name to search: ").casefold()
        print("Search results")
        show_students([student for student in students if student["last"].casefold() == name])


def main():
    students = []
    print("Student Grade Management")
    while True:
        print(MENU)
        choice = read_line("Choose 1-8: ")
        if choice == "8":
            print("Goodbye!")
            return
        if choice == "1":
            add_student(students)
        elif choice in ("2", "3", "4", "5", "6", "7"):
            report(students, choice)
        else:
            print("Choose a number from 1 to 8.")


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nGoodbye!")
