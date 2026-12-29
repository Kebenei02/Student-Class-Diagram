from flask import Flask, jsonify, request

app = Flask(__name__)

# Temporary student records
students = {
    "STU001": {
        "name": "John Smith",
        "age": 20,
        "email": "john@example.com",
        "course": "Computer Science"
    }
}

# GET - Retrieve all students
@app.route('/students', methods=['GET'])
def get_students():
    return jsonify(students)


# POST - Register a new student
@app.route('/students', methods=['POST'])
def add_student():
    data = request.get_json()

    if not data:
        return jsonify({"error": "Student data is required"}), 400

    student_id = data.get("studentId")

    if not student_id:
        return jsonify({"error": "Student ID is required"}), 400

    if student_id in students:
        return jsonify({"error": "Student already exists"}), 409

    students[student_id] = {
        "name": data.get("name"),
        "age": data.get("age"),
        "email": data.get("email"),
        "course": data.get("course")
    }

    return jsonify({
        "message": "Student registered successfully",
        "student": students[student_id]
    }), 201

    # PUT - Update an existing student
@app.route('/students/<student_id>', methods=['PUT'])
def update_student(student_id):
    if student_id not in students:
        return jsonify({"error": "Student not found"}), 404

    data = request.get_json()

    if not data:
        return jsonify({"error": "Student data is required"}), 400

    students[student_id].update({
        "name": data.get("name", students[student_id]["name"]),
        "age": data.get("age", students[student_id]["age"]),
        "email": data.get("email", students[student_id]["email"]),
        "course": data.get("course", students[student_id]["course"])
    })

    return jsonify({
        "message": "Student updated successfully",
        "student": students[student_id]
    }), 200
    
    # DELETE - Remove a student
@app.route('/students/<student_id>', methods=['DELETE'])
def delete_student(student_id):
    if student_id not in students:
        return jsonify({"error": "Student not found"}), 404

    del students[student_id]

    return jsonify({
        "message": "Student deleted successfully"
    }), 200

# Run the application
if __name__ == '__main__':
    app.run(debug=True)