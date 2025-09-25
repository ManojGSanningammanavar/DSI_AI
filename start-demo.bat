@echo off
echo.
echo 🧠 Campus NeuroTwin - AI-First Campus Digitization
echo ================================================
echo.

:: Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python is not installed or not in PATH
    echo Please install Python 3.8+ and try again
    pause
    exit /b 1
)

:: Check if Node.js is installed
node --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Node.js is not installed or not in PATH
    echo Please install Node.js 16+ and try again
    pause
    exit /b 1
)

echo ✅ Prerequisites verified
echo.

:: Start backend
echo 🚀 Starting backend server...
cd backend
start "Campus NeuroTwin Backend" cmd /k "pip install -r requirements.txt && python main.py"

:: Wait a moment for backend to start
timeout /t 5 /nobreak > nul

:: Start frontend
echo 🎨 Starting frontend dashboard...
cd ..\frontend
start "Campus NeuroTwin Frontend" cmd /k "npm install && npm start"

echo.
echo 🎉 Campus NeuroTwin is starting up!
echo.
echo 🔗 Access your application:
echo    🖥️  Frontend Dashboard: http://localhost:3000
echo    🔧 Backend API: http://localhost:8000
echo    📖 API Documentation: http://localhost:8000/docs
echo.
echo 💡 Both backend and frontend are starting in separate windows
echo 📊 Check the console windows for startup progress
echo.

:: Optional: Wait and open browser
echo ⏳ Waiting 30 seconds for services to start...
timeout /t 30 /nobreak > nul

echo 🌐 Opening dashboard in browser...
start http://localhost:3000

echo.
echo 🚀 Ready for hackathon demo!
echo.
pause
