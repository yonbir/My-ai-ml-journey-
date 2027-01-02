# This file contains the Student class.


class Student:
    def __init__(self, student_id, name, age, department):
        # Each Student object stores its information in a dictionary.
        self.details = {
            "id": student_id,
            "name": name,
            "age": age,
            "department": department
        }
