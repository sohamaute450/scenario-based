class Student:
    def __init__(self, roll_number, name, marks):
        self.roll_number = roll_number
        self.name = name
        self.marks = marks

    def get_grade(self):
        if self.marks >= 90:
            return "A"
        elif self.marks >= 75:
            return "B"
        elif self.marks >= 60:
            return "C"
        else:
            return "F"

    def display(self):
        print("Roll Number:", self.roll_number)
        print("Name:", self.name)
        print("Marks:", self.marks)
        print("Grade:", self.get_grade())
       


class College:
    def __init__(self):
        self.students = []

    def add_student(self, student):
        self.students.append(student)

    def display_students(self):
        print("\n===== All Student Details =====")
        for student in self.students:
            student.display()


# Create College object
college = College()

# Create Student objects
s1 = Student(101, "Soham", 92)
s2 = Student(102, "Rahul", 78)
s3 = Student(103, "Priya", 65)
s4 = Student(104, "Amit", 45)

# Add students to college
college.add_student(s1)
college.add_student(s2)
college.add_student(s3)
college.add_student(s4)

# Display all students
college.display_students()
