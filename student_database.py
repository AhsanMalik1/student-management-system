class Student:
    def __init__(self, student_id, name, department, is_enrolled=False):
        self.__student_id = student_id
        self.__name = name
        self.__department = department
        self.__is_enrolled = is_enrolled

    def get_student_id(self):
        return self.__student_id

    def get_name(self):
        return self.__name

    def get_department(self):
        return self.__department

    def is_enrolled(self):
        return self.__is_enrolled

    def enroll(self):
        if self.__is_enrolled:
            print("Student is already enrolled.")
        else:
            self.__is_enrolled = True
            print("Student enrolled successfully.")

    def drop(self):
        if not self.__is_enrolled:
            print("Student is already dropped.")
        else:
            self.__is_enrolled = False
            print("Student dropped successfully.")

    def view_info(self):
        print(f"ID: {self.__student_id}")
        print(f"Name: {self.__name}")
        print(f"Department: {self.__department}")
        print(f"Enrolled: {self.__is_enrolled}")


class StudentDatabase:
    student_list = []

    @classmethod
    def add_student(cls, student):
        cls.student_list.append(student)

    @classmethod
    def enroll_student(cls, student_id):
        for student in cls.student_list:
            if student.get_student_id() == student_id:
                student.enroll()
                return
        print("Student not found.")

    @classmethod
    def drop_student(cls, student_id):
        for student in cls.student_list:
            if student.get_student_id() == student_id:
                student.drop()
                return
        print("Student not found.")

    @classmethod
    def view_all_students(cls):
        if not cls.student_list:
            print("No students found.")
        for student in cls.student_list:
            print("\n--- Student Info ---")
            student.view_info()


def menu():
    while True:
        print("\n===== Student Management System =====")
        print("1. View All Students")
        print("2. Enroll Student")
        print("3. Drop Student")
        print("4. Add Student")
        print("5. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            StudentDatabase.view_all_students()

        elif choice == "2":
            student_id = input("Enter Student ID: ")
            StudentDatabase.enroll_student(student_id)

        elif choice == "3":
            student_id = input("Enter Student ID: ")
            StudentDatabase.drop_student(student_id)

        elif choice == "4":
            sid = input("Enter ID: ")
            name = input("Enter Name: ")
            dept = input("Enter Department: ")

            student = Student(sid, name, dept)
            StudentDatabase.add_student(student)
            print("Student added successfully.")

        elif choice == "5":
            print("Exiting...")
            break

        else:
            print("Invalid choice. Try again.")


menu()