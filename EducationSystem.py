# MULTILEVEL INHERITANCE TASK
# 🎯 Scenario: Education System
# 👉 Class 1: School
# school_name
# method → show_school()
# 👉 Class 2: Teacher (inherits School)
# teacher_name
# subject
# method → show_teacher()
# 👉 Class 3: Student (inherits Teacher)
# student_name
# grade
# method → show_student()

# 🧑‍💻 Task:
# Create 2 students
# Use super() in all classes
# Print full hierarchy details

# Class 1: School
class School:
    def __init__(self, school_name):
        self.school_name = school_name
    def show_school(self):
        print("School Name:", self.school_name)
class Teacher(School):
    def __init__(self, school_name, teacher_name, subject):
        super().__init__(school_name)
        self.teacher_name = teacher_name
        self.subject = subject
    def show_teacher(self):
        print("Teacher Name:", self.teacher_name)
        print("Subject:", self.subject)
class Student(Teacher):
    def __init__(self, school_name, teacher_name, subject, student_name, grade):
        super().__init__(school_name, teacher_name, subject)
        self.student_name = student_name
        self.grade = grade
    def show_student(self):
        print("Student Name:", self.student_name)
        print("Grade:", self.grade)
s1 = Student("ABC School", "Ravi", "Maths", "Maharshi", "A")
s2 = Student("XYZ School", "Anjali", "Science", "Vamsi", "B")
print("----- Student 1 Details -----")
s1.show_school()
s1.show_teacher()
s1.show_student()

print("----- Student 2 Details -----")
s2.show_school()
s2.show_teacher()
s2.show_student()