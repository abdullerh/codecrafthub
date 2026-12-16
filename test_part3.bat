@echo off
set URL=http://127.0.0.1:5000/api/courses
set J=-H "Content-Type: application/json"
echo ===== Test 3: Get Specific Course (GET) =====
curl -s -w "HTTP %%{http_code}" %URL%/1
echo.
echo.
echo ===== Test 4: Update Course (PUT) =====
curl -s -w "HTTP %%{http_code}" -X PUT %URL%/1 %J% -d "{\"status\":\"In Progress\"}"
echo.
pause
