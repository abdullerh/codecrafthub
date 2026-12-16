@echo off
set URL=http://127.0.0.1:5000/api/courses
set J=-H "Content-Type: application/json"
echo ===== Test 5: Delete Course (DELETE) =====
curl -s -w "HTTP %%{http_code}" -X DELETE %URL%/1
echo.
echo ===== Test 6: Missing Required Fields (expect 400) =====
curl -s -w "HTTP %%{http_code}" -X POST %URL% %J% -d "{\"name\":\"Incomplete Course\"}"
echo.
echo ===== Test 7: Invalid Status Value (expect 400) =====
curl -s -w "HTTP %%{http_code}" -X POST %URL% %J% -d "{\"name\":\"Test Course\",\"description\":\"Test\",\"target_date\":\"2027-01-31\",\"status\":\"Invalid Status\"}"
echo.
echo ===== Test 8: Course Not Found (expect 404) =====
curl -s -w "HTTP %%{http_code}" %URL%/999
echo.
pause
