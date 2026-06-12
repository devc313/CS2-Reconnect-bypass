@echo off
title Reconnect Bypass - Build

echo ============================================
echo   Reconnect Bypass - Builder
echo ============================================
echo.

:: Check Python
where python >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Python not found! Please install Python 3.8+ from python.org
    pause
    exit /b 1
)

:: Install PyInstaller
echo [*] Installing PyInstaller...
pip install pyinstaller
if %errorlevel% neq 0 (
    echo [ERROR] Failed to install PyInstaller.
    pause
    exit /b 1
)

:: Clean old builds
if exist "dist" (
    echo [*] Cleaning old build...
    rmdir /s /q "dist"
)
if exist "build" (
    rmdir /s /q "build"
)
if exist "*.spec" del /q "*.spec"

:: Build
echo [*] Building executable...
pyinstaller --onefile --noconsole --name "ReconnectBypass" reconnect_bypass.py
if %errorlevel% neq 0 (
    echo [ERROR] Build failed!
    pause
    exit /b 1
)

:: Clean build artifacts
echo [*] Cleaning build artifacts...
if exist "build" rmdir /s /q "build"
del /q "ReconnectBypass.spec" 2>nul

echo.
echo ============================================
echo   SUCCESS! Executable created:
echo   %~dp0dist\ReconnectBypass.exe
echo ============================================
echo.
pause
