@echo off
title Reconnect Bypass

if exist "%~dp0dist\ReconnectBypass.exe" (
    "%~dp0dist\ReconnectBypass.exe"
) else (
    python "%~dp0reconnect_bypass.py"
    if %errorlevel% neq 0 (
        echo.
        echo Something went wrong. Make sure you ran install.bat first.
        pause
    )
)
