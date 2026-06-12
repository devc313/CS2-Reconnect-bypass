@echo off
title Reconnect Bypass
python reconnect_bypass.py
if %errorlevel% neq 0 (
    echo.
    echo Something went wrong. Make sure you ran install.bat first.
    pause
)
