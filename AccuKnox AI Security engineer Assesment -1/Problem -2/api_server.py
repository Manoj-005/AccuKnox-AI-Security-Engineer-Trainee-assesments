from flask import Flask, jsonify
app = Flask(__name__)
students = [
    {"name": "Arun", "score": 80},
    {"name": "Priya", "score": 90},
    {"name": "Kumar", "score": 70},
    {"name": "Divya", "score": 85},
    {"name": "Ravi", "score": 75}
]

@app.route("/students", methods=["GET"])
def get_students():
    return jsonify(students)
if __name__ == "__main__":
    app.run(debug=True)
