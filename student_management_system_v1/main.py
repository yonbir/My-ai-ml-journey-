# Main file: displays the menu and starts the program.

from management import StudentManagementSystem


def show_menu():
    print("\n====== Student Management System ======")
    print("1. Add student")
    print("2. View students")
    print("3. Update student")
    print("4. Delete student")
    print("5. Exit")


def main():
    # Create an object from the StudentManagementSystem class.
    system = StudentManagementSystem()

    while True:
        show_menu()
        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            system.add_student()
        elif choice == "2":
            system.view_students()
        elif choice == "3":
            system.update_student()
        elif choice == "4":
            system.delete_student()
        elif choice == "5":
            print("Thank you for using the Student Management System.")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 5.")


# Start the program when main.py is run directly.
if __name__ == "__main__":
    main()
