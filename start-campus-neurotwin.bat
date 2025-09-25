@echo off
echo.
echo ====================================
echo    🧠 Campus NeuroTwin v2.0
echo    AI-Powered Digital Campus
echo ====================================
echo.

echo Starting Backend Server...
cd backend
start "Campus NeuroTwin Backend" cmd /k "python main_simple_working.py"

timeout /t 3

echo Starting Frontend Server...
cd ..\frontend
start "Campus NeuroTwin Frontend" cmd /k "npm start"

echo.
echo ✅ Both servers are starting!
echo.
echo 🔗 Frontend will be available at: http://localhost:3000
echo 📡 Backend will be available at: http://localhost:8000
echo 📖 API Documentation at: http://localhost:8000/docs
echo.
echo Press any key to close this window...
pause >nul
