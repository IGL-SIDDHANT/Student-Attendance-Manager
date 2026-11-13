#NAME:SIDDHANT SUMAN
#ERP:RU-26-02554
#PS NO.:06
#SECTION:B2
#SEMESTER:1ST
#YEAR:1ST
#COURSE:B.TECH 
#BRANCH:CSE CORE



"""
Student Attendance Manager
Language: Python 3

This program allows a user to:
1. Add students
2. Mark daily attendance (P/A)
3. View an individual student's attendance percentage
4. Display students below 75% attendance
5. View all students
6. Save and load records using attendance.txt
"""

import json  # Used to save/load data in JSON format
import os    # Used to check if attendance.txt file exists

# --- Configuration Constants ---
DATA_FILE = "attendance.txt"  # File to store all student records permanently
MINIMUM_ATTENDANCE = 75.0  # Minimum required attendance percentage

def load_students():
    """Load student records from the file when the program starts - File Handling"""
    # If file does not exist, it means first time run, so return empty list
    if not os.path.exists(DATA_FILE):
        return []

    try:
        # Open file in read mode
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            students = json.load(file)  # Convert JSON data back to Python list

        # Check if loaded data is valid list
        if isinstance(students, list):
            return students

        print("Warning: attendance.txt has an invalid format. Starting with empty records.")
        return []

    except (json.JSONDecodeError, OSError):
        # Handles case when file is empty or corrupted
        print("Warning: Could not read attendance.txt. Starting with empty records.")
        return []

def save_students(students):
    """Save all student records to the file after every change"""
    try:
        # Open file in write mode, indent=4 makes file readable
        with open(DATA_FILE, "w", encoding="utf-8") as file:
            json.dump(students, file, indent=4)  # Convert Python list to JSON
        return True
    except OSError:
        print("Error: Records could not be saved.")
        return False

def find_student(students, roll_no):
    """Find and return a student using their roll number - Linear Search"""
    for student in students:
        if student["roll_no"] == roll_no:
            return student
    return None  # Return None if student not found

def add_student(students):
    """Add a new student to the records - TestCase 1"""
    roll_text = input("Enter Roll Number: ").strip()

    # Validation: Roll number must be digits only
    if not roll_text.isdigit():
        print("Invalid roll number. Please enter numbers only.")
        return

    roll_no = int(roll_text)  # Convert string to integer

    # Check for duplicate roll number
    if find_student(students, roll_no) is not None:
        print("A student with this roll number already exists.")
        return

    name = input("Enter Student Name: ").strip()

    # Validation: Name cannot be empty
    if not name:
        print("Student name cannot be empty.")
        return

    # Create new student dictionary - Initially 0 classes held and attended
    student = {
        "roll_no": roll_no,
        "name": name,
        "held": 0,      # Total classes held
        "attended": 0   # Total classes attended
    }

    students.append(student)  # Add to list
    if save_students(students):  # Save to file
        # Exact output as per PS No. 6 image: Student added:101 | Aman | Held:0 | Attended:0
        print(f"Student added:{roll_no} | {name} | Held:0 | Attended:0")

def mark_attendance(students):
    """Mark one day's attendance for a student - TestCase 3"""
    roll_text = input("Enter Roll Number: ").strip()

    if not roll_text.isdigit():
        print("Invalid roll number. Please enter numbers only.")
        return

    roll_no = int(roll_text)
    student = find_student(students, roll_no)

    if student is None:
        # Handles TestCase 3(a) - Roll number not found
        print(f"Roll number {roll_no} not found.")
        return

    status = input("Enter Attendance (P for Present / A for Absent): ")
    status = status.strip().upper()  # Normalize to uppercase, P or A

    if status not in ("P", "A"):
        # Handles TestCase 3(b) - Invalid status
        print("Invalid status. Enter P or A.")
        return

    # One class is held in both cases
    student["held"] += 1

    if status == "P":
        # If Present, attended also increases
        student["attended"] += 1
        print(f"Attendance marked Present for {student['name']}.")
    else:
        # If Absent, only held increases
        print(f"Attendance marked Absent for {student['name']}.")

    save_students(students)  # Persist to file

def calculate_percentage(student):
    """Calculate attendance percentage safely - Avoid divide by zero"""
    if student["held"] == 0:
        return 0.0  # No classes held yet, so 0%

    # Formula: (Attended / Held) * 100
    return (student["attended"] / student["held"]) * 100

def show_percentage(students):
    """Display the attendance percentage of one student - TestCase 2"""
    roll_text = input("Enter Roll Number: ").strip()

    if not roll_text.isdigit():
        print("Invalid roll number. Please enter numbers only.")
        return

    roll_no = int(roll_text)
    student = find_student(students, roll_no)

    if student is None:
        print(f"Roll number {roll_no} not found.")
        return

    if student["held"] == 0:
        # Handles TestCase 2 - Boundary Condition (No classes held)
        print(f"{student['name']}: Attendance 0.00% (no classes held yet)")
        return

    percentage = calculate_percentage(student)
    print(
        f"{student['name']}: Attendance {percentage:.2f}% "
        f"(Attended: {student['attended']}/{student['held']})"
    )

def show_shortage_list(students):
    """Display students whose attendance is below 75% - TestCase 4"""
    # Exact header as per image: Below 75%:
    print("Below 75%:")
    found = False  # Flag to check if any student found below 75%

    for student in students:
        percentage = calculate_percentage(student)

        # Only students with < 75% are shortage students
        if percentage < MINIMUM_ATTENDANCE:
            print(
                f"{student['roll_no']} | {student['name']} | "
                f"{percentage:.2f}%"
            )
            found = True

    if not found:
        print("No students are below 75% attendance.")
    # Note: Aman 75.00% meets requirement, so he will NOT appear in list

def show_all_students(students):
    """Display all students and their attendance details"""
    if not students:
        print("No student records found.")
        return

    print("\nAll Student Records")
    print("-" * 65)
    # Table header with fixed width formatting
    print(f"{'Roll No.':<12}{'Name':<20}{'Held':<10}{'Attended':<12}{'Percentage'}")
    print("-" * 65)

    for student in students:
        percentage = calculate_percentage(student)
        # Print each student in table format
        print(
            f"{student['roll_no']:<12}{student['name']:<20}"
            f"{student['held']:<10}{student['attended']:<12}"
            f"{percentage:.2f}%"
        )

def main():
    """Display the menu and run the selected operation - Bare Minimum Requirement"""
    students = load_students()  # Load old records at program start

    print("Welcome to Student Attendance Manager!")

    while True:
        print("\n========== MAIN MENU ==========")
        print("1. Add Student")
        print("2. Mark Attendance")
        print("3. Show Attendance Percentage")
        print("4. Show Shortage List (Below 75%)")
        print("5. View All Students")
        print("6. Exit")
        print("===============================")

        choice = input("Enter your choice (1-6): ").strip()

        if choice == "1":
            add_student(students)
        elif choice == "2":
            mark_attendance(students)
        elif choice == "3":
            show_percentage(students)
        elif choice == "4":
            show_shortage_list(students)
        elif choice == "5":
            show_all_students(students)
        elif choice == "6":
            save_students(students)  # Save before exit
            print("Thank you for using Student Attendance Manager!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 6.")

# Program entry point
if __name__ == "__main__":
    main()