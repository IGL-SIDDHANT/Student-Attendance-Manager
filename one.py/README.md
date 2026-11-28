# Student Attendance Manager

## Overview
A menu-driven Python 3 console application for maintaining student attendance.

## Features
- Add a student using a unique roll number.
- Mark daily attendance as Present (P) or Absent (A).
- Calculate an individual student's attendance percentage.
- List students whose attendance is below 75%.
- View all student records.
- Load records at startup and save changes to `attendance.txt`.
- Validate roll numbers and attendance status.
- Avoid division by zero when no classes have been held.

## Requirements
- Python 3
- No external Python libraries are required.

## How to run
1. Keep `student_attendance_manager.py` and `attendance.txt` in the same folder.
2. Open a terminal or command prompt in that folder.
3. Run:

   ```bash
   python student_attendance_manager.py
   ```

## Attendance formula

Attendance Percentage = (Classes Attended / Classes Held) x 100

The minimum required attendance is 75%.

## Menu
1. Add Student
2. Mark Attendance
3. Show Attendance Percentage
4. Show Shortage List
5. View All Students
6. Exit

## Data storage
The program stores a list of student dictionaries in `attendance.txt` using JSON format.
Each student has these fields:
- `roll_no`
- `name`
- `held`
- `attended`

## Testing the assignment's four test cases
Start with an empty `attendance.txt` containing `[]`.

### Test case 1: Normal input
- Choose 1.
- Roll number: 101
- Name: Aman
- Expected: `Student added: [101 | Aman | Held: 0 | Attended: 0]`

### Test case 2: Boundary / minimum input
- Choose 3.
- Roll number: 101
- Expected: `Aman: Attendance 0.00% (no classes held yet).`

### Test case 3: Invalid input
- Choose 2 and enter roll number 999.
- Expected: `Roll number 999 not found.`
- Choose 2 again, enter roll number 101 and status X.
- Expected: `Invalid status. Enter P or A only.`

### Test case 4: Different valid scenario
For Aman to have 4 classes held and 3 attended, mark attendance four times: P, P, P, A.
Add Riya with roll number 102. Mark her attendance four times: P, P, A, A.
Then choose 4.
Expected shortage result includes:
`102 | Riya | 50.00%`
Aman has 75.00%, so he is not included in the below-75% list.

Note: The test cases use the same saved records in order. If you want to repeat from the beginning, replace the contents of `attendance.txt` with `[]`.

## Concepts used
- Lists
- Dictionaries
- Functions
- Loops
- Conditional statements
- File handling
- Input validation

## MENTOR DETAILS
- Name: Mr. Satyaprakash Sethy
- GitHub: @SATYAPRAKASHSETHY
- Role: Python Mentor/ Technical Guide
