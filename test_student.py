import io
import unittest
from contextlib import redirect_stdout

from student import Student


class StudentTest(unittest.TestCase):

    def setUp(self):
        self.student = Student(
            "STU001",
            "Ian",
            20,
            "ian@example.com",
            "Software Engineering"
        )

    def test_student_creation(self):
        self.assertEqual(self.student.student_id, "STU001")
        self.assertEqual(self.student.name, "Ian")
        self.assertEqual(self.student.age, 20)
        self.assertEqual(self.student.email, "ian@example.com")
        self.assertEqual(self.student.course, "Software Engineering")

    def test_register_student(self):
        output = io.StringIO()
        with redirect_stdout(output):
            self.student.register_student()

        self.assertIn(
            "Student registered successfully!",
            output.getvalue()
        )

    def test_display_details(self):
        output = io.StringIO()
        with redirect_stdout(output):
            self.student.display_details()

        displayed_details = output.getvalue()
        self.assertIn("Student ID: STU001", displayed_details)
        self.assertIn("Name: Ian", displayed_details)
        self.assertIn("Age: 20", displayed_details)
        self.assertIn("Email: ian@example.com", displayed_details)
        self.assertIn("Course: Software Engineering", displayed_details)

    def test_update_details(self):
        output = io.StringIO()
        with redirect_stdout(output):
            self.student.update_details(
                "Ian",
                21,
                "ian.new@example.com",
                "Computer Science"
            )

        self.assertIn(
            "Student details updated successfully!",
            output.getvalue()
        )
        self.assertEqual(self.student.name, "Ian")
        self.assertEqual(self.student.age, 21)
        self.assertEqual(self.student.email, "ian.new@example.com")
        self.assertEqual(self.student.course, "Computer Science")


if __name__ == "__main__":
    unittest.main()
