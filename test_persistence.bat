@echo off
cd /d "%~dp0"
echo ===== Add a course (POST) =====
curl -s -w "HTTP %%{http_code}" -X POST http://127.0.0.1:5000/api/courses -H "Content-Type: application/json" -d "{\"name\":\"Python Basics\",\"description\":\"Learn Python fundamentals\",\"target_date\":\"2027-01-31\",\"status\":\"Not Started\"}"
echo.
echo.
echo ===== Contents of courses.json (data persisted to file) =====
echo ^> type courses.json
type courses.json
echo.
pause
