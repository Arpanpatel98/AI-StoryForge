
@echo off
setlocal EnableExtensions

title Streamlit Application Launcher

REM ==========================================
REM CONFIGURATION
REM ==========================================

cd /d "%~dp0"

set "APP_FILE=app.py"
set "PORT=8501"
set "URL=http://localhost:%PORT%"
set "PYTHON=python"

echo.
echo ==========================================
echo       STREAMLIT APP LAUNCHER
echo ==========================================
echo.

REM ==========================================
REM CHECK APP FILE
REM ==========================================

if not exist "%APP_FILE%" (
    echo ERROR: %APP_FILE% not found!
    echo Place this launcher in the same folder as app.py.
    pause
    exit /b 1
)

REM ==========================================
REM CHECK PYTHON
REM ==========================================

%PYTHON% --version >nul 2>&1

if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH.
    echo Install Python and enable Add Python to PATH.
    pause
    exit /b 1
)

REM ==========================================
REM CHECK STREAMLIT
REM ==========================================

%PYTHON% -m streamlit --version >nul 2>&1

if errorlevel 1 (
    echo Streamlit is not installed.
    echo Installing Streamlit...
    %PYTHON% -m pip install streamlit

    if errorlevel 1 (
        echo ERROR: Streamlit installation failed.
        pause
        exit /b 1
    )
)

REM ==========================================
REM START STREAMLIT SERVER
REM ==========================================

echo Starting Streamlit application...
echo.

start "Streamlit Server" /min cmd /c "%PYTHON% -m streamlit run "%APP_FILE%" --server.port %PORT% --server.headless true"

REM ==========================================
REM WAIT FOR SERVER TO START
REM ==========================================

echo Waiting for Streamlit server...

set /a COUNT=0

:WAIT_SERVER

timeout /t 1 /nobreak >nul

powershell -NoProfile -Command "try { $r = Invoke-WebRequest -UseBasicParsing -Uri '%URL%/_stcore/health' -TimeoutSec 2; if ($r.StatusCode -eq 200) { exit 0 } else { exit 1 } } catch { exit 1 }" >nul 2>&1

if not errorlevel 1 goto OPEN_BROWSER

set /a COUNT+=1

if %COUNT% GEQ 30 (
    echo.
    echo ERROR: Streamlit did not start within 30 seconds.
    echo Check the Streamlit Server window for errors.
    pause
    exit /b 1
)

goto WAIT_SERVER

REM ==========================================
REM OPEN BROWSER
REM ==========================================

:OPEN_BROWSER

echo.
echo Streamlit is running!
echo Opening browser...
start "" "%URL%"

echo.
echo ==========================================
echo Application URL: %URL%
echo.
echo Keep this launcher open while using the app.
echo Press CTRL+C or close this window to stop.
echo ==========================================
echo.

REM ==========================================
REM KEEP LAUNCHER OPEN
REM ==========================================

:KEEP_RUNNING
timeout /t 2 /nobreak >nul
goto KEEP_RUNNING
