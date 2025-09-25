# Campus NeuroTwin - PowerShell Start Script
Write-Host "🧠 Campus NeuroTwin - AI-First Campus Digitization" -ForegroundColor Cyan
Write-Host "================================================" -ForegroundColor Cyan
Write-Host ""

# Check if Python is available
try {
    $pythonVersion = python --version
    Write-Host "✅ Python found: $pythonVersion" -ForegroundColor Green
} catch {
    Write-Host "❌ Python not found. Please install Python 3.8+ and try again." -ForegroundColor Red
    exit 1
}

# Check if Node.js is available
try {
    $nodeVersion = node --version
    Write-Host "✅ Node.js found: $nodeVersion" -ForegroundColor Green
} catch {
    Write-Host "❌ Node.js not found. Please install Node.js 16+ and try again." -ForegroundColor Red
    exit 1
}

Write-Host ""
Write-Host "🚀 Starting Campus NeuroTwin services..." -ForegroundColor Yellow
Write-Host ""

# Start backend in new window
Write-Host "🔧 Starting backend server..." -ForegroundColor Blue
Start-Process powershell -ArgumentList "-NoExit", "-Command", "cd '$PWD\backend'; python main_simple.py"

# Wait a bit for backend to start
Start-Sleep -Seconds 3

# Start frontend in new window
Write-Host "🎨 Starting frontend dashboard..." -ForegroundColor Blue
Start-Process powershell -ArgumentList "-NoExit", "-Command", "cd '$PWD\frontend'; npm start"

Write-Host ""
Write-Host "🎉 Campus NeuroTwin is starting up!" -ForegroundColor Green
Write-Host ""
Write-Host "🔗 Access your application:" -ForegroundColor White
Write-Host "   🖥️  Frontend Dashboard: http://localhost:3000" -ForegroundColor Cyan
Write-Host "   🔧 Backend API: http://localhost:8000" -ForegroundColor Cyan
Write-Host "   📖 API Documentation: http://localhost:8000/docs" -ForegroundColor Cyan
Write-Host ""
Write-Host "💡 Both services are starting in separate PowerShell windows" -ForegroundColor Yellow
Write-Host "📊 Check those windows for startup progress" -ForegroundColor Yellow
Write-Host ""

# Wait a bit then open browser
Write-Host "⏳ Waiting 30 seconds for services to fully start..." -ForegroundColor Yellow
Start-Sleep -Seconds 30

Write-Host "🌐 Opening dashboard in browser..." -ForegroundColor Green
Start-Process "http://localhost:3000"

Write-Host ""
Write-Host "🚀 Ready for hackathon demo!" -ForegroundColor Green
Write-Host ""
Write-Host "Press any key to continue..." -ForegroundColor White
$null = $Host.UI.RawUI.ReadKey('NoEcho,IncludeKeyDown')
