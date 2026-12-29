# Student Class Project

## Project Overview
This project demonstrates a Student Class implementation using Python and a simple REST API developed with Flask.

The program allows users to:
- Create student records.
- Register students.
- Display student details.
- Update student information.
- Delete student records.

## Project Structure

```text
Your-Repository/
├── README.md
├── Java-Archive/
│   ├── README.md
│   ├── Student.java
│   └── StudentTest.java
└── Python/
    ├── student.py
    ├── test_student.py
    └── app.py
```

## Technologies Used
- Python
- Flask
- Visual Studio Code
- GitHub
- Python unittest framework
- Postman

## HTTP Methods

The Flask API supports the following HTTP methods:

| Method | Endpoint | Description |
|---|---|---|
| GET | `/students` | Retrieve all students |
| POST | `/students` | Register a new student |
| PUT | `/students/<student_id>` | Update student details |
| DELETE | `/students/<student_id>` | Delete a student |

## Running the API

1. Open a terminal in the Python folder.
2. Install Flask:

```bash
py -m pip install flask
```

3. Start the API:

```bash
py app.py
```

4. Open Postman and use:

```text
http://127.0.0.1:5000/students
```

## Testing

The project includes automated tests using Python's built-in `unittest` framework.

To run the tests, open a terminal in the Python folder and enter:

```bash
py -m unittest -v
```

The API was also tested using Postman to verify the GET, POST, PUT and DELETE methods.

## Author
Student Class Project