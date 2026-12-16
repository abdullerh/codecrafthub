# CodeCraftHub 📚

A simple, beginner-friendly **personalized learning platform API** where developers can track the courses they want to learn.

Built with **Python** and **Flask**, CodeCraftHub stores data in a plain **JSON file** — no database, no login, no complicated setup. It's designed to help you learn the basics of **REST APIs**.

---

## 1. Project Overview

CodeCraftHub lets you:

- Add courses you plan to take
- View all your courses, or one course by its ID
- Update a course (for example, change its status to *In Progress*)
- Delete courses you no longer need

Each course has:

| Field | Description | Example |
|---|---|---|
| `id` | Unique number, created automatically | `1` |
| `name` | Course name (**required**) | `"Python Basics"` |
| `description` | What the course is about (**required**) | `"Learn Python fundamentals"` |
| `target_date` | When you want to finish, `YYYY-MM-DD` (**required**) | `"2027-01-31"` |
| `status` | `Not Started`, `In Progress` or `Completed` (**required**) | `"Not Started"` |
| `created_at` | When the course was added, created automatically | `"2026-12-16 21:56:00"` |

---

## 2. Features

- ✅ Full **CRUD** (Create, Read, Update, Delete) REST API
- ✅ Data saved in `courses.json` — created automatically on first run
- ✅ Auto-generated course IDs and timestamps
- ✅ Input validation:
  - Required fields must be present
  - Status must be one of the 3 allowed values
  - Date must use the `YYYY-MM-DD` format
- ✅ Clear error messages with correct HTTP status codes (400, 404)
- ✅ Consistent JSON responses with a `success` flag
- ✅ Ready-made test scripts for Windows
- ✅ **Web dashboard** (`dashboard.html`, generated with Bolt.new) to add, view, edit and delete courses in the browser

---

## 3. Installation (Step by Step)

### Prerequisites

- **Python 3.8+** — check with:
  ```bash
  python --version
  ```
- **pip** (comes with Python)
- **curl** (built into Windows 10/11, macOS and Linux)

### Steps

1. **Open a terminal** (Command Prompt on Windows, Terminal on macOS/Linux).

2. **Go to the project folder:**
   ```bash
   cd path/to/codecrafthub
   ```

3. **(Optional but recommended) Create a virtual environment:**
   ```bash
   python -m venv venv
   ```
   Activate it:
   - Windows: `venv\Scripts\activate`
   - macOS/Linux: `source venv/bin/activate`

4. **Install the dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

---

## 4. Running the Application

```bash
python app.py
```

You should see:

```
 * Running on http://127.0.0.1:5000
```

The API is now live at **http://127.0.0.1:5000**. Keep this terminal open while you use the API. Press `CTRL + C` to stop the server.

> 💡 Debug mode is on, so the server reloads automatically when you edit `app.py`.

### Open the dashboard

With the server running, open **http://localhost:5000/** in your browser to use the CodeCraftHub dashboard.

You can also open `dashboard.html` with VS Code's **Live Server** extension (right-click → *Open with Live Server*). It calls the API at `http://localhost:5000/api/courses`, which allows cross-origin requests (CORS).

---

## 5. API Endpoints

Base URL: `http://127.0.0.1:5000`

| Method | Endpoint | What it does | Success code |
|---|---|---|---|
| `POST` | `/api/courses` | Add a new course | 201 |
| `GET` | `/api/courses` | Get all courses | 200 |
| `GET` | `/api/courses/<id>` | Get one course | 200 |
| `PUT` | `/api/courses/<id>` | Update a course | 200 |
| `DELETE` | `/api/courses/<id>` | Delete a course | 200 |

> **Windows note:** Windows Command Prompt needs double quotes, with inner quotes escaped as `\"`. Examples below show both versions.

### ➕ Add a course — `POST /api/courses`

**macOS/Linux:**
```bash
curl -X POST http://127.0.0.1:5000/api/courses \
  -H "Content-Type: application/json" \
  -d '{"name": "Python Basics", "description": "Learn Python fundamentals", "target_date": "2027-01-31", "status": "Not Started"}'
```

**Windows (Command Prompt):**
```cmd
curl -X POST http://127.0.0.1:5000/api/courses -H "Content-Type: application/json" -d "{\"name\":\"Python Basics\",\"description\":\"Learn Python fundamentals\",\"target_date\":\"2027-01-31\",\"status\":\"Not Started\"}"
```

**Response — 201 Created:**
```json
{
  "success": true,
  "message": "Course added successfully",
  "course": {
    "id": 1,
    "name": "Python Basics",
    "description": "Learn Python fundamentals",
    "target_date": "2027-01-31",
    "status": "Not Started",
    "created_at": "2026-12-16 21:56:00"
  }
}
```

### 📋 Get all courses — `GET /api/courses`

```bash
curl http://127.0.0.1:5000/api/courses
```

**Response — 200 OK:**
```json
{
  "success": true,
  "count": 1,
  "courses": [
    {
      "id": 1,
      "name": "Python Basics",
      "description": "Learn Python fundamentals",
      "target_date": "2027-01-31",
      "status": "Not Started",
      "created_at": "2026-12-16 21:56:00"
    }
  ]
}
```

### 🔍 Get one course — `GET /api/courses/<id>`

```bash
curl http://127.0.0.1:5000/api/courses/1
```

**Response — 200 OK:**
```json
{
  "success": true,
  "course": { "id": 1, "name": "Python Basics", "...": "..." }
}
```

### ✏️ Update a course — `PUT /api/courses/<id>`

Send only the fields you want to change.

**macOS/Linux:**
```bash
curl -X PUT http://127.0.0.1:5000/api/courses/1 \
  -H "Content-Type: application/json" \
  -d '{"status": "In Progress"}'
```

**Windows:**
```cmd
curl -X PUT http://127.0.0.1:5000/api/courses/1 -H "Content-Type: application/json" -d "{\"status\":\"In Progress\"}"
```

**Response — 200 OK:**
```json
{
  "success": true,
  "message": "Course updated successfully",
  "course": { "id": 1, "status": "In Progress", "...": "..." }
}
```

### 🗑️ Delete a course — `DELETE /api/courses/<id>`

```bash
curl -X DELETE http://127.0.0.1:5000/api/courses/1
```

**Response — 200 OK:**
```json
{
  "success": true,
  "message": "Course 1 deleted successfully"
}
```

### ⚠️ Error responses

| Situation | Code | Example response |
|---|---|---|
| Missing required fields | 400 | `{"success": false, "error": "Missing required fields: description, target_date, status"}` |
| Invalid status | 400 | `{"success": false, "error": "Invalid status. Must be one of: Not Started, In Progress, Completed"}` |
| Wrong date format | 400 | `{"success": false, "error": "Invalid target_date. Use format YYYY-MM-DD"}` |
| Body is not valid JSON | 400 | `{"success": false, "error": "Request body must be valid JSON"}` |
| Course ID doesn't exist | 404 | `{"success": false, "error": "Course not found"}` |

---

## 6. Testing

Make sure the server is running (`python app.py`) in one terminal, then test in a **second** terminal.

### Option A: Ready-made test scripts (Windows)

Double-click these files (or run them from Command Prompt) in order:

| Script | Tests |
|---|---|
| `test_part1.bat` | Test 1 — Add a course |
| `test_part2.bat` | Test 2 — Get all courses |
| `test_part3.bat` | Tests 3–4 — Get one course, update it |
| `test_part4.bat` | Tests 5–8 — Delete, missing fields, invalid status, course not found |
| `test_api.bat` | Runs a full test sequence in one go |

Each script prints the response and its HTTP status code.

> 💡 For a clean run, reset the data first by replacing the contents of `courses.json` with `[]`.

### Option B: Run curl commands manually

Use the commands in [API Endpoints](#5-api-endpoints). Suggested order:

1. Add a course → expect **201**
2. Get all courses → expect **200** with `count: 1`
3. Get course 1 → expect **200**
4. Update course 1 → expect **200**, status changed
5. Delete course 1 → expect **200**
6. Add a course with only a name → expect **400**
7. Add a course with status `"Done"` → expect **400**
8. Get course 999 → expect **404**

Add `-w " HTTP %{http_code}"` to any curl command to see the status code (on Windows `.bat` files, use `%%{http_code}`).

### Option C: Postman

Create a request, choose the method, enter the URL, and for `POST`/`PUT` go to **Body → raw → JSON** and paste the JSON payload.

---

## 7. Troubleshooting

| Problem | Cause | Fix |
|---|---|---|
| `ModuleNotFoundError: No module named 'flask'` | Flask isn't installed | Run `pip install -r requirements.txt` |
| `Could not find a suitable TLS CA certificate bundle` when running pip | An environment variable (often set by another program, e.g. PostgreSQL) points to a missing certificate file | In Command Prompt run `set REQUESTS_CA_BUNDLE=`, `set CURL_CA_BUNDLE=` and `set SSL_CERT_FILE=`, then retry. To fix permanently, delete the variable in Windows **Environment Variables**. |
| `Address already in use` / port 5000 busy | Another program is using port 5000 | Change `port=5000` to `port=5001` at the bottom of `app.py`, and use `5001` in your URLs |
| `curl: (7) Failed to connect` | Server isn't running | Start it with `python app.py` and keep that window open |
| `"Request body must be valid JSON"` on Windows | Single quotes don't work in Command Prompt | Use double quotes with escaped inner quotes: `"{\"status\":\"In Progress\"}"` |
| `415 Unsupported Media Type` or JSON ignored | Missing header | Add `-H "Content-Type: application/json"` |
| `404 Course not found` | That ID doesn't exist (maybe deleted) | Run `GET /api/courses` to see existing IDs |
| `courses.json` got corrupted | File was edited by hand with a mistake | Replace its contents with `[]` |

---

## 8. Project Structure

```
codecrafthub/
├── app.py             # The Flask application: routes, validation and JSON file helpers
├── dashboard.html     # Frontend dashboard (HTML/CSS/JS) generated with Bolt.new
├── courses.json       # Data file where courses are stored (auto-created as [])
├── requirements.txt   # Python dependencies (flask)
├── README.md          # This documentation
├── test_api.bat       # Full test sequence (Windows)
├── test_part1.bat     # Test 1: add a course
├── test_part2.bat     # Test 2: get all courses
├── test_part3.bat     # Tests 3–4: get one, update
├── test_part4.bat     # Tests 5–8: delete and error cases
├── test_persistence.bat # Adds a course, then shows courses.json to prove data persists
├── run_server.bat     # Double-click to start the server (Windows)
└── .gitignore         # Files Git should ignore (cache, virtual env, IDE settings)
```

### How `app.py` is organized

1. **JSON file helpers** — `load_courses()` reads the file, `save_courses()` writes it, `next_id()` generates IDs, `find_course()` looks up a course by ID.
2. **Validation helpers** — `validate_date()` checks the date format, `validate_fields()` checks required fields and allowed status values.
3. **API endpoints** — one function per route (`create_course`, `get_courses`, `get_course`, `update_course`, `delete_course`).
4. **App start** — `app.run(debug=True, port=5000)` starts the server.

### How data storage works

Every request **loads** the full list of courses from `courses.json`, **changes** it in memory, then **saves** it back. This is simple and perfect for learning, but not suitable for many users at once — a real app would use a database.

---

## 🎓 What You'll Learn

- How REST APIs map HTTP methods (GET, POST, PUT, DELETE) to actions
- How to send and receive JSON
- How to validate input and return proper HTTP status codes
- How to test an API with curl

Happy learning! 🚀
