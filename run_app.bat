@echo off
echo Installing dependencies...
pip install -r requirements.txt
echo.
echo Starting Certificate System...
echo Access at http://127.0.0.1:5000
echo Login: Santhosh / Santhosh23
echo.
python app.py
pause
