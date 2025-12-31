@echo off
title Cheat All Lala - Pranay M
echo.
echo  ============================================
echo       Cheat All Lala - Pranay M
echo       Starting Application...
echo  ============================================
echo.

:: Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python is not installed or not in PATH!
    echo Please install Python 3.8+ from https://python.org
    pause
    exit /b 1
)

:: Run the application
python cheat_all_lala.py

:: If there's an error, pause to show it
if errorlevel 1 (
    echo.
    echo [ERROR] Application encountered an error.
    pause
)
