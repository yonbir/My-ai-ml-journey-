# This file contains the class that manages student records.

from student import Student


class StudentManagementSystem:
    def __init__(self):
        # This list will hold Student objects while the program is running.
        self.students = []

    def add_student(self):
        print("\n--- Add Student ---")

        student_id = input("Enter student ID: ").strip()

        # Check whether the ID is already being used.
        for student in self.students:
            if student.details["id"] == student_id:
                print("A student with this ID already exists.")
                return

        name = input("Enter student name: ").strip()
        age_text = input("Enter student age: ").strip()
        department = input("Enter department: ").strip()

        # Make sure that no field is empty.
        if student_id == "" or name == "" or age_text == "" or department == "":
            print("All fields are required. Student was not added.")
            return

        # Check that age contains digits and is greater than zero.
        if not age_text.isdigit():
            print("Age must be a positive whole number.")
            return

        age = int(age_text)

        if age <= 0:
            print("Age must be greater than zero.")
            return

        # Create a Student object and add it to the list.
        new_student = Student(student_id, name, age, department)
        self.students.append(new_student)

        print("Student added successfully.")

    def view_students(self):
        print("\n--- Student Records ---")

        if len(self.students) == 0:
            print("There are no student records yet.")
            return

        # Go through the list and display each Student object's dictionary.
        for student in self.students:
            print("-------------------------")
            print("ID:", student.details["id"])
            print("Name:", student.details["name"])
            print("Age:", student.details["age"])
            print("Department:", student.details["department"])

        print("-------------------------")

    def update_student(self):
        print("\n--- Update Student ---")

        student_id = input("Enter the ID of the student to update: ").strip()

        # Search for the student with the given ID.
        for student in self.students:
            if student.details["id"] == student_id:
                print("Leave a field empty if you do not want to change it.")

                new_name = input("New name: ").strip()
                new_age_text = input("New age: ").strip()
                new_department = input("New department: ").strip()

                if new_name != "":
                    student.details["name"] = new_name

                if new_age_text != "":
                    if not new_age_text.isdigit() or int(new_age_text) <= 0:
                        print("Invalid age. The age was not changed.")
                    else:
                        student.details["age"] = int(new_age_text)

                if new_department != "":
                    student.details["department"] = new_department

                print("Student record updated.")
                return

        print("Student ID not found.")

    def delete_student(self):
        print("\n--- Delete Student ---")

        student_id = input("Enter the ID of the student to delete: ").strip()

        # Find the student before trying to remove the object from the list.
        for student in self.students:
            if student.details["id"] == student_id:
                confirmation = input(
                    "Are you sure you want to delete this student? (yes/no): "
                ).strip().lower()

                if confirmation == "yes":
                    self.students.remove(student)
                    print("Student deleted successfully.")
                else:
                    print("Delete operation cancelled.")

                return

        print("Student ID not found.")
