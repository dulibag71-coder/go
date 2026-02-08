@echo off
echo [1/4] Installing Backend Dependencies...
cd backend
python -m pip install -r requirements.txt

echo [2/4] Installing Frontend Dependencies...
cd ../frontend
npm install

echo [3/4] Starting Backend (New Window)...
start cmd /k "cd ../backend && uvicorn app.main:app --host 0.0.0.0 --port 8000"

echo [4/4] Starting Frontend (New Window)...
start cmd /k "npm run dev"

echo.
echo All services are starting! 
echo Frontend: http://localhost:3000
echo Backend API Docs: http://localhost:8000/docs
pause
