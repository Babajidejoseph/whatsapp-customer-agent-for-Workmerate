@echo off
echo ============================================================
echo KILLING ALL UVICORN/PYTHON PROCESSES
echo ============================================================
echo.

REM Kill all Python processes
taskkill /F /IM python.exe /T 2>nul

echo.
echo All Python processes terminated.
echo.
echo Now start fresh:
echo   uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
echo.
echo ============================================================
pause
