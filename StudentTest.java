import org.junit.jupiter.api.Test;

import java.io.ByteArrayOutputStream;
import java.io.PrintStream;

import static org.junit.jupiter.api.Assertions.assertNotNull;
import static org.junit.jupiter.api.Assertions.assertTrue;

class StudentTest {

    @Test
    void testStudentCreation() {
        Student student = new Student(
                "STU001",
                "Ian",
                20,
                "ian@example.com",
                "Software Engineering"
        );

        assertNotNull(student);
    }

    @Test
    void testRegisterStudent() {
        Student student = new Student(
                "STU001",
                "Ian",
                20,
                "ian@example.com",
                "Software Engineering"
        );

        String output = captureOutput(student::registerStudent);

        assertTrue(output.contains("Student registered successfully!"));
    }

    @Test
    void testDisplayDetails() {
        Student student = new Student(
                "STU001",
                "Ian",
                20,
                "ian@example.com",
                "Software Engineering"
        );

        String output = captureOutput(student::displayDetails);

        assertTrue(output.contains("Student ID: STU001"));
        assertTrue(output.contains("Name: Ian"));
        assertTrue(output.contains("Age: 20"));
        assertTrue(output.contains("Email: ian@example.com"));
        assertTrue(output.contains("Course: Software Engineering"));
    }

    @Test
    void testUpdateDetails() {
        Student student = new Student(
                "STU001",
                "Ian",
                20,
                "ian@example.com",
                "Software Engineering"
        );

        String output = captureOutput(() -> student.updateDetails(
                "Ian",
                21,
                "ian.new@example.com",
                "Computer Science"
        ));

        assertTrue(output.contains("Student details updated successfully!"));

        String updatedDetails = captureOutput(student::displayDetails);

        assertTrue(updatedDetails.contains("Name: Ian"));
        assertTrue(updatedDetails.contains("Age: 21"));
        assertTrue(updatedDetails.contains("Email: ian.new@example.com"));
        assertTrue(updatedDetails.contains("Course: Computer Science"));
    }

    private String captureOutput(Runnable action) {
        PrintStream originalOut = System.out;
        ByteArrayOutputStream output = new ByteArrayOutputStream();

        try (PrintStream testOut = new PrintStream(output)) {
            System.setOut(testOut);
            action.run();
        } finally {
            System.setOut(originalOut);
        }

        return output.toString();
    }
}
