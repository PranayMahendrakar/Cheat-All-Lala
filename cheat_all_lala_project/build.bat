@echo off
title Cheat All Lala - Build EXE
echo.
echo  ============================================
echo       Cheat All Lala - Pranay M
echo       Build Executable
echo  ============================================
echo.

:: Check if PyInstaller is installed
pip show pyinstaller >nul 2>&1
if errorlevel 1 (
    echo [INFO] Installing PyInstaller...
    pip install pyinstaller
    echo.
)

echo [INFO] Building executable...
echo.

:: Build with PyInstaller
:: --onefile: Single .exe file
:: --windowed: No console window
:: --name: Output name
:: Add --icon=your_icon.ico if you have an icon

pyinstaller --onefile --windowed --name "Cheat All Lala" cheat_all_lala.py

echo.
if exist "dist\Cheat All Lala.exe" (
    echo  ============================================
    echo       BUILD SUCCESSFUL!
    echo  ============================================
    echo.
    echo  Your executable is at:
    echo  dist\Cheat All Lala.exe
    echo.
    echo  You can now distribute this single file!
) else (
    echo  [ERROR] Build failed! Check errors above.
)
echo.
pause
