class Student:
    """Represents a student and their course information."""

    def __init__(self, student_id, name, age, email, course):
        self.student_id = student_id
        self.name = name
        self.age = age
        self.email = email
        self.course = course

    def register_student(self):
        """Display a student registration confirmation."""
        print("Student registered successfully!")

    def display_details(self):
        """Display the student's details."""
        print("\n--- Student Details ---")
        print(f"Student ID: {self.student_id}")
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")
        print(f"Email: {self.email}")
        print(f"Course: {self.course}")

    def update_details(self, name, age, email, course):
        """Update the student's details."""
        self.name = name
        self.age = age
        self.email = email
        self.course = course
        print("Student details updated successfully!")


if __name__ == "__main__":
    # Create a student object
    student = Student(
        "STU001",
        "Ian",
        20,
        "ian@example.com",
        "Software Engineering"
    )

    # Register and display the student
    student.register_student()
    student.display_details()

    # Update the student's information
    student.update_details(
        "Ian",
        20,
        "ian.new@example.com",
        "Computer Science"
    )

    # Display the updated information
    student.display_details()
