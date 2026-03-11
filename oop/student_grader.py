class Student:

    def __init__(self, name, marks):
        self.__name = name
        self.__marks = marks

    def calculate_grade(self):

        if self.__marks >= 90:
            return "A"
        elif self.__marks >= 80:
            return "B"
        elif self.__marks >= 70:
            return "C"
        elif self.__marks >= 60:
            return "D"
        else:
            return "F"

    def display_result(self):
        grade = self.calculate_grade()
        print(f"Student: {self.__name} | Marks: {self.__marks} | Grade: {grade}")


# Create 5 students
students = [
    Student("Ali", 95),
    Student("Amina", 83),
    Student("John", 74),
    Student("Sara", 61),
    Student("David", 50)
]

# Display results
for student in students:
    student.display_result()