@echo off
set URL=http://127.0.0.1:5000/api/courses
set J=-H "Content-Type: application/json"
echo ===== Test 2: Get All Courses (GET) =====
curl -s -w "HTTP %%{http_code}" %URL%
echo.
pause
