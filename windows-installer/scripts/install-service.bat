@echo off
REM Install Nair-CRM as Windows Service

echo Installing Nair-CRM Windows Service...

cd /d "%~dp0\.."

REM Check if running as administrator
net session >nul 2>&1
if errorlevel 1 (
    echo ERROR: This script must be run as Administrator
    echo Right-click and select "Run as administrator"
    pause
    exit /b 1
)

REM Activate virtual environment
call venv\Scripts\activate.bat

REM Install the service
echo Installing service...
python scripts\nair_service.py install

if errorlevel 1 (
    echo ERROR: Failed to install service
    pause
    exit /b 1
)

REM Set service to start automatically
echo Configuring service for automatic startup...
sc config NairCRM start= auto

REM Start the service
echo Starting service...
net start NairCRM

if errorlevel 1 (
    echo WARNING: Service installed but failed to start
    echo You can start it manually from Services or by running:
    echo   net start NairCRM
) else (
    echo Service installed and started successfully!
    echo.
    echo The service will now start automatically when Windows boots.
    echo You can access Nair-CRM at: http://127.0.0.1:8000
)

pause
