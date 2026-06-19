class Students:
     def __init__(self, name, age, student_id, course):
         self.name = name
         self.age = age
         self.student_id = student_id
         self.course = course
         
     def display_student_info(self):
         print(f"Name: {self.name}")
         print(f"Age: {self.age}")
         print(f"Student ID: {self.student_id}")
         print(f"Course: {self.course}")
         
         
students = []

 
student1 = Students(
    101,
    "Arief",
    25,
    "Python Full Stack"
)

student2 = Students(
    102,
    "Rahman",
    23,
    "Django"
)

students.append(student1)
students.append(student2)
for student in students:
    student.display_student_info()
    print("-" * 30)



