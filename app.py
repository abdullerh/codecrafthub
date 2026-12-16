"""
CodeCraftHub - a simple personalized learning platform API.

Developers can track courses they want to learn.
Data is stored in a local JSON file (courses.json) - no database needed.
"""

import json
import os
from datetime import datetime

from flask import Flask, jsonify, request, send_from_directory

app = Flask(__name__)


@app.after_request
def add_cors_headers(response):
    """Allow the frontend dashboard (e.g. built with Bolt) to call this API from another origin."""
    response.headers["Access-Control-Allow-Origin"] = "*"
    response.headers["Access-Control-Allow-Methods"] = "GET, POST, PUT, DELETE, OPTIONS"
    response.headers["Access-Control-Allow-Headers"] = "Content-Type"
    # Lets pages on public sites (like the Bolt preview) reach this local server in Chrome
    if request.headers.get("Access-Control-Request-Private-Network") == "true":
        response.headers["Access-Control-Allow-Private-Network"] = "true"
    return response

DATA_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "courses.json")
VALID_STATUSES = ["Not Started", "In Progress", "Completed"]
REQUIRED_FIELDS = ["name", "description", "target_date", "status"]


# ---------- JSON file helpers ----------

def load_courses():
    """Read all courses from the JSON file. Creates the file if it doesn't exist."""
    if not os.path.exists(DATA_FILE):
        save_courses([])
        return []
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, OSError):
        return []


def save_courses(courses):
    """Write the list of courses back to the JSON file."""
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(courses, f, indent=2)


def next_id(courses):
    """Return the next available course id."""
    return max((c["id"] for c in courses), default=0) + 1


def find_course(courses, course_id):
    """Return the course with the given id, or None."""
    return next((c for c in courses if c["id"] == course_id), None)


# ---------- Validation helpers ----------

def validate_date(value):
    """Return True if value is a valid YYYY-MM-DD date."""
    try:
        datetime.strptime(value, "%Y-%m-%d")
        return True
    except (ValueError, TypeError):
        return False


def validate_fields(data, partial=False):
    """Validate course data. Returns an error message, or None if valid."""
    if not partial:
        missing = [f for f in REQUIRED_FIELDS if not str(data.get(f, "")).strip()]
        if missing:
            return f"Missing required fields: {', '.join(missing)}"
    if "status" in data and data["status"] not in VALID_STATUSES:
        return f"Invalid status. Must be one of: {', '.join(VALID_STATUSES)}"
    if "target_date" in data and not validate_date(data["target_date"]):
        return "Invalid target_date. Use format YYYY-MM-DD"
    return None


# ---------- Dashboard (frontend generated with Bolt) ----------

BASE_DIR = os.path.dirname(os.path.abspath(__file__))


@app.route("/")
def dashboard():
    """Serve the CodeCraftHub learning dashboard (dashboard.html) at http://localhost:5000/"""
    return send_from_directory(BASE_DIR, "dashboard.html")


# ---------- API endpoints ----------

@app.route("/api/courses", methods=["POST"])
def create_course():
    """Create a new course."""
    data = request.get_json(silent=True)
    if not data:
        return jsonify({"success": False, "error": "Request body must be valid JSON"}), 400

    error = validate_fields(data)
    if error:
        return jsonify({"success": False, "error": error}), 400

    courses = load_courses()
    course = {
        "id": next_id(courses),
        "name": data["name"].strip(),
        "description": data["description"].strip(),
        "target_date": data["target_date"],
        "status": data["status"],
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    }
    courses.append(course)
    save_courses(courses)
    return jsonify({"success": True, "message": "Course added successfully", "course": course}), 201


@app.route("/api/courses", methods=["GET"])
def get_courses():
    """Return all courses."""
    courses = load_courses()
    return jsonify({"success": True, "count": len(courses), "courses": courses}), 200


@app.route("/api/courses/<int:course_id>", methods=["GET"])
def get_course(course_id):
    """Return a single course by id."""
    course = find_course(load_courses(), course_id)
    if course is None:
        return jsonify({"success": False, "error": "Course not found"}), 404
    return jsonify({"success": True, "course": course}), 200


@app.route("/api/courses/<int:course_id>", methods=["PUT"])
def update_course(course_id):
    """Update an existing course. Only the fields sent are changed."""
    data = request.get_json(silent=True)
    if not data:
        return jsonify({"success": False, "error": "Request body must be valid JSON"}), 400

    courses = load_courses()
    course = find_course(courses, course_id)
    if course is None:
        return jsonify({"success": False, "error": "Course not found"}), 404

    error = validate_fields(data, partial=True)
    if error:
        return jsonify({"success": False, "error": error}), 400

    for field in REQUIRED_FIELDS:
        if field in data:
            value = data[field]
            course[field] = value.strip() if isinstance(value, str) else value

    save_courses(courses)
    return jsonify({"success": True, "message": "Course updated successfully", "course": course}), 200


@app.route("/api/courses/<int:course_id>", methods=["DELETE"])
def delete_course(course_id):
    """Delete a course by id."""
    courses = load_courses()
    course = find_course(courses, course_id)
    if course is None:
        return jsonify({"success": False, "error": "Course not found"}), 404

    courses.remove(course)
    save_courses(courses)
    return jsonify({"success": True, "message": f"Course {course_id} deleted successfully"}), 200


if __name__ == "__main__":
    load_courses()  # make sure courses.json exists
    print("- CodeCraftHub API is starting...")
    print(f"- Data will be stored in: {DATA_FILE}")
    print("- API will be available at: http://localhost:5000")
    print("- Dashboard: http://localhost:5000/")
    app.run(debug=True, port=5000)
