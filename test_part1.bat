@echo off
set URL=http://127.0.0.1:5000/api/courses
set J=-H "Content-Type: application/json"
echo ===== Test 1: Add a New Course (POST) =====
curl -s -w "HTTP %%{http_code}" -X POST %URL% %J% -d "{\"name\":\"Python Basics\",\"description\":\"Learn Python fundamentals including variables, loops, and functions\",\"target_date\":\"2027-01-31\",\"status\":\"Not Started\"}"
echo.
pause
