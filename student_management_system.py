
# Student Management System
# Python OOP Assignment
# Django Batch-14 Module-4

# Parent Class
class Student:

    def __init__(self, name, student_id, email, age, department, marks=None):
        self.name = name
        self.student_id = student_id
        self.__email = email       # Encapsulation
        self.age = age
        self.department = department
        self.__marks = marks if marks is not None else []

    # Getter method for private email
    def get_email(self):
        return self.__email

    # Setter method for private email
    def set_email(self, email):
        self.__email = email

    # Display student information
    def display_info(self):
        print("\n----- Student Information -----")
        print("Name:", self.name)
        print("Student ID:", self.student_id)
        print("Email:", self.__email)
        print("Age:", self.age)
        print("Department:", self.department)
        print("Student Type:", self.get_student_type())

    # Calculate result
    # *marks demonstrates Method Overloading
    def calculate_result(self, *marks):

        if marks:
            student_marks = list(marks)
        else:
            student_marks = self.__marks

        if not student_marks:
            print("No marks available.")
            return

        if any(mark < 0 or mark > 100 for mark in student_marks):
            print("Marks must be between 0 and 100.")
            return

        total = sum(student_marks)
        average = total / len(student_marks)

        print("\n----- Student Result -----")
        print("Total Marks:", total)
        print("Average Marks:", round(average, 2))

        if average >= 80:
            grade = "A+"
        elif average >= 70:
            grade = "A"
        elif average >= 60:
            grade = "A-"
        elif average >= 50:
            grade = "B"
        elif average >= 40:
            grade = "C"
        elif average >= 33:
            grade = "D"
        else:
            grade = "F"

        print("Grade:", grade)

    # Parent method
    def get_student_type(self):
        return "General Student"


# Child Class 1
class UndergraduateStudent(Student):

    def __init__(self, name, student_id, email, age,
                 department, semester, marks=None):

        super().__init__(
            name, student_id, email, age, department, marks
        )

        self.semester = semester

    # Method Overriding
    def get_student_type(self):
        return "Undergraduate Student"

    # Overriding display_info
    def display_info(self):
        super().display_info()
        print("Semester:", self.semester)


# Child Class 2
class GraduateStudent(Student):

    def __init__(self, name, student_id, email, age,
                 department, research_topic, marks=None):

        super().__init__(
            name, student_id, email, age, department, marks
        )

        self.research_topic = research_topic

    # Method Overriding
    def get_student_type(self):
        return "Graduate Student"

    # Overriding display_info
    def display_info(self):
        super().display_info()
        print("Research Topic:", self.research_topic)


# Main Program
students = []


def add_undergraduate_student():

    print("\n--- Add Undergraduate Student ---")

    name = input("Enter Name: ")
    student_id = input("Enter Student ID: ")
    email = input("Enter Email: ")
    age = int(input("Enter Age: "))
    department = input("Enter Department: ")
    semester = input("Enter Semester: ")

    student = UndergraduateStudent(
        name, student_id, email, age, department, semester
    )

    students.append(student)

    print("\nUndergraduate Student Added Successfully!")


def add_graduate_student():

    print("\n--- Add Graduate Student ---")

    name = input("Enter Name: ")
    student_id = input("Enter Student ID: ")
    email = input("Enter Email: ")
    age = int(input("Enter Age: "))
    department = input("Enter Department: ")
    research_topic = input("Enter Research Topic: ")

    student = GraduateStudent(
        name, student_id, email, age, department, research_topic
    )

    students.append(student)

    print("\nGraduate Student Added Successfully!")


def display_all_students():

    if not students:
        print("\nNo students found.")
        return

    print("\n========== All Students ==========")

    for student in students:
        student.display_info()
        print("---------------------------------")


def calculate_student_result():

    if not students:
        print("\nNo students available.")
        return

    student_id = input("Enter Student ID: ")

    for student in students:

        if student.student_id == student_id:

            print("\nStudent:", student.name)

            marks_input = input(
                "Enter marks separated by spaces "
                "(or press Enter to use stored marks): "
            )

            if marks_input.strip():
                marks = tuple(map(float, marks_input.split()))
                student.calculate_result(*marks)
            else:
                student.calculate_result()

            return

    print("\nStudent not found!")


# Main Menu
def main():

    while True:

        print("\n===================================")
        print("       STUDENT MANAGEMENT SYSTEM")
        print("===================================")
        print("1. Add Undergraduate Student")
        print("2. Add Graduate Student")
        print("3. Display All Students")
        print("4. Calculate Student Result")
        print("5. Exit")
        print("===================================")

        choice = input("Enter Your Choice: ")

        try:
            if choice == "1":
                add_undergraduate_student()

            elif choice == "2":
                add_graduate_student()

            elif choice == "3":
                display_all_students()

            elif choice == "4":
                calculate_student_result()

            elif choice == "5":
                print("\nThank you for using Student Management System!")
                break

            else:
                print("\nInvalid Choice! Please try again.")

        except ValueError:
            print("\nInvalid input! Please enter valid information.")


# Creating Objects and Demonstrating Polymorphism
if __name__ == "__main__":

    main()
