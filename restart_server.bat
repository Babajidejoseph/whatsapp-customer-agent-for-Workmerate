@echo off
echo ============================================================
echo WhatsApp Agent - Server Restart Script
echo ============================================================
echo.
echo Step 1: Please STOP the running uvicorn server
echo         - Go to the terminal running uvicorn
echo         - Press Ctrl+C to stop it
echo.
echo Step 2: After stopping, press any key here to continue...
pause >nul
echo.
echo Step 3: Starting fresh uvicorn server...
echo.
cd /d "%~dp0"
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
