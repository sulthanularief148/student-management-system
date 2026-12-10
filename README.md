# Student Management System (Python CLI)

**A menu-driven command-line app in plain Python for adding, finding and updating student records.**

![Python](https://img.shields.io/badge/Python-3.6%2B-3776AB?logo=python&logoColor=white)

> This is a **learning / practice project** focused on core Python: classes, functions, lists, input validation and a simple program loop.

## Overview

The program runs an interactive menu in the terminal. Each student is stored as an object of a `Students` class (ID, name, age, course) in an in-memory list, so records last for the current session only.

## Features

- **Add a student** with ID, name, age and course; duplicate student IDs are rejected
- **Find a student** by ID and print a formatted record card
- **Update a student**: press Enter on any field to keep its current value
- After each new student is added, the full list of students is printed
- Clear menu loop with input handling for invalid choices

## Tech Stack

| | |
|---|---|
| Language | Python 3 (uses f-strings, so 3.6 or newer) |
| Dependencies | None: standard library only |
| Storage | In-memory list (no database or file storage) |

## Project Structure

```
student-management-system/
├── main.py   # Students class, add / find / update functions and the menu loop
└── test.py   # Placeholder script (prints a test message; no automated tests yet)
```

## Getting Started

```bash
git clone https://github.com/sulthanularief148/student-management-system.git
cd student-management-system
python3 main.py
```

### Example session

```
========================================
Student Management System
========================================
1. Add Student
2. Find Students
3. Update Student
4. Exit
Enter Choice: 1
Enter Student ID : S101
Enter Student name : Asha
Enter Student age : 20
Enter Student course : Computer Science
Student Added Successfully
------------------------------
Name: Asha
Age: 20
Student ID: S101
Course: Computer Science
------------------------------
```

## Ideas for Next Steps

Natural extensions for practice:

- Delete a student and list all students from the menu
- Save records to a JSON or CSV file (or SQLite) so they persist between runs
- Validate numeric input for age so a typo does not stop the program
- Replace `test.py` with real unit tests using `unittest` or `pytest`

---

Built by Sulthanul Arief — WebFarm Technovate (https://webfarmtech.com) · https://arief.pro
