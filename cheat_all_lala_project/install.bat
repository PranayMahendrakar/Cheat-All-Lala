@echo off
title Cheat All Lala - Installer
echo.
echo  ============================================
echo       Cheat All Lala - Pranay M
echo       Dependency Installer
echo  ============================================
echo.

:: Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python is not installed!
    echo.
    echo Please install Python 3.8+ from:
    echo https://www.python.org/downloads/
    echo.
    echo Make sure to check "Add Python to PATH" during installation!
    echo.
    pause
    exit /b 1
)

echo [OK] Python found!
python --version
echo.

:: Upgrade pip
echo [1/2] Upgrading pip...
python -m pip install --upgrade pip
echo.

:: Install requirements
echo [2/2] Installing dependencies...
pip install openai google-genai pyaudiowpatch numpy keyboard
echo.

:: Check installation
echo.
echo  ============================================
echo       Installation Complete!
echo  ============================================
echo.
echo To run the application:
echo   1. Double-click run.bat
echo   OR
echo   2. Run: python cheat_all_lala.py
echo.
echo To build .exe:
echo   pip install auto-py-to-exe
echo   auto-py-to-exe
echo.
pause
