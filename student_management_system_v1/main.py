# Student Management System
# Version 1: Functions and basic Python concepts only

students = []


def add_student():
    print("\n--- Add Student ---")

    student_id = input("Enter student ID: ").strip()

    # Check that the ID is not already used.
    for student in students:
        if student["id"] == student_id:
            print("A student with this ID already exists.")
            return

    name = input("Enter student name: ").strip()
    age_text = input("Enter student age: ").strip()
    department = input("Enter department: ").strip()

    # Make sure the required information is entered.
    if student_id == "" or name == "" or age_text == "" or department == "":
        print("All fields are required. Student was not added.")
        return

    # Check that age is a whole number.
    if not age_text.isdigit():
        print("Age must be a positive whole number.")
        return

    age = int(age_text)

    if age <= 0:
        print("Age must be greater than zero.")
        return

    student = {
        "id": student_id,
        "name": name,
        "age": age,
        "department": department
    }

    students.append(student)
    print("Student added successfully.")


def view_students():
    print("\n--- Student Records ---")

    if len(students) == 0:
        print("There are no student records yet.")
        return

    for student in students:
        print("-------------------------")
        print("ID:", student["id"])
        print("Name:", student["name"])
        print("Age:", student["age"])
        print("Department:", student["department"])

    print("-------------------------")


def update_student():
    print("\n--- Update Student ---")

    student_id = input("Enter the ID of the student to update: ").strip()

    for student in students:
        if student["id"] == student_id:
            print("Leave a field empty if you do not want to change it.")

            new_name = input("New name: ").strip()
            new_age_text = input("New age: ").strip()
            new_department = input("New department: ").strip()

            if new_name != "":
                student["name"] = new_name

            if new_age_text != "":
                if not new_age_text.isdigit() or int(new_age_text) <= 0:
                    print("Invalid age. The age was not changed.")
                else:
                    student["age"] = int(new_age_text)

            if new_department != "":
                student["department"] = new_department

            print("Student record updated.")
            return

    print("Student ID not found.")


def delete_student():
    print("\n--- Delete Student ---")

    student_id = input("Enter the ID of the student to delete: ").strip()

    for student in students:
        if student["id"] == student_id:
            confirmation = input(
                "Are you sure you want to delete this student? (yes/no): "
            ).strip().lower()

            if confirmation == "yes":
                students.remove(student)
                print("Student deleted successfully.")
            else:
                print("Delete operation cancelled.")

            return

    print("Student ID not found.")


def show_menu():
    print("\n====== Student Management System ======")
    print("1. Add student")
    print("2. View students")
    print("3. Update student")
    print("4. Delete student")
    print("5. Exit")


def main():
    while True:
        show_menu()
        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            update_student()
        elif choice == "4":
            delete_student()
        elif choice == "5":
            print("Thank you for using the Student Management System.")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 5.")


# Start the program.
if __name__ == "__main__":
    main()
