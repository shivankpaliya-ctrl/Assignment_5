class Student:
    pass

student1 = Student()
student2 = Student()

student1.name = 'Alice'
student1.marks = 85

students = {student1.name: student1.marks}

name = (input("Enter the student's name: "))
try:
    print(f"{name}'s marks: {students[name]}")
except KeyError:
    print("student not found")

