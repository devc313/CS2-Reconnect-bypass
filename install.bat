@echo off
title Reconnect Bypass - Installing Dependencies
echo Installing PyQt5...
pip install PyQt5
if %errorlevel% neq 0 (
    echo Failed to install PyQt5. Make sure Python is installed and pip is available.
    pause
    exit /b 1
)
echo.
echo All dependencies installed successfully!
pause
