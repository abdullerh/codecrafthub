@echo off
set URL=http://127.0.0.1:5000/api/courses
echo ===== 1. CREATE course (POST) =====
curl -s -X POST %URL% -H "Content-Type: application/json" -d "{\"name\":\"Python Basics\",\"description\":\"Learn Python fundamentals\",\"target_date\":\"2027-01-31\",\"status\":\"Not Started\"}"
echo.
echo.
echo ===== 2. CREATE second course (POST) =====
curl -s -X POST %URL% -H "Content-Type: application/json" -d "{\"name\":\"Flask REST APIs\",\"description\":\"Build REST APIs with Flask\",\"target_date\":\"2027-02-28\",\"status\":\"In Progress\"}"
echo.
echo.
echo ===== 3. GET all courses =====
curl -s %URL%
echo.
echo ===== 4. GET course 1 =====
curl -s %URL%/1
echo.
echo ===== 5. UPDATE course 1 status (PUT) =====
curl -s -X PUT %URL%/1 -H "Content-Type: application/json" -d "{\"status\":\"In Progress\"}"
echo.
echo ===== 6. VALIDATION - invalid status (expect 400) =====
curl -s -w "HTTP %%{http_code}" -X POST %URL% -H "Content-Type: application/json" -d "{\"name\":\"Test\",\"description\":\"x\",\"target_date\":\"2027-01-01\",\"status\":\"Done\"}"
echo.
echo.
echo ===== 7. VALIDATION - missing fields (expect 400) =====
curl -s -w "HTTP %%{http_code}" -X POST %URL% -H "Content-Type: application/json" -d "{\"name\":\"Test\"}"
echo.
echo.
echo ===== 8. GET course that does not exist (expect 404) =====
curl -s -w "HTTP %%{http_code}" %URL%/99
echo.
echo.
echo ===== 9. DELETE course 2 =====
curl -s -X DELETE %URL%/2
echo.
echo ===== 10. GET all courses (after delete) =====
curl -s %URL%
echo.
echo ===== DONE =====
pause
