class Students:
    def __init__(self, student_id, name, age, course):
        self.name = name
        self.age = age
        self.student_id = student_id
        self.course = course

    def display_student_info(self):
        print("-" * 30)
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")
        print(f"Student ID: {self.student_id}")
        print(f"Course: {self.course}")
        print("-" * 30)


students = []


def find_students(student_id):
    for student in students:
        if student.student_id == student_id:
            return student


def add_students():

    student_id = input("Enter Student ID : ")
    if find_students(student_id):
        print("Student ID Already Exists")
        return
    name = str(input("Enter Student name : "))
    age = int(input("Enter Student age : "))
    course = input("Enter Student course : ")
    student = Students(student_id, name, age, course)

    students.append(student)
    print("Student Added Successfully")
    student.display_student_info()
    print("\nAll Students:")
    for student in students:
        student.display_student_info()


def update_student():
    student_id = input("Enter Student ID to update: ")

    student = find_students(student_id)

    if student:

        print("\nLeave blank to keep existing value")

        name = input(f"Name ({student.name}): ")
        age = input(f"Age ({student.age}): ")
        course = input(f"Course ({student.course}): ")

        if name:
            student.name = name

        if age:
            student.age = int(age)

        if course:
            student.course = course

        print("Student Updated Successfully")

    else:
        print("Student Not Found")


while True:
    print("\n")
    print("=" * 40)
    print("Student Management System")
    print("=" * 40)
    print("1. Add Student")
    print("2. Find Students")
    print("3. Update Student")
    print("4. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        add_students()
    elif choice == "2":
        student_id = input("Enter Student ID to find: ")
        student = find_students(student_id)

        if student:
            student.display_student_info()
        else:
            print("Student not found")
    elif choice == "3":
        update_student()

    elif choice == "4":
        print("Exiting...")
        break

    else:
        print("Invalid Choice")
