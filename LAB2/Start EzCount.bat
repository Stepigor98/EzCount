@echo off
setlocal
cd /d "%~dp0" || exit /b 1

set "VENV_PYTHON=.venv\Scripts\python.exe"
if not exist "%VENV_PYTHON%" (
    py -3 -c "import sys; sys.exit(sys.version_info < (3, 10))" >nul 2>&1
    if not errorlevel 1 (
        py -3 -m venv .venv || goto failed
    ) else (
        python -c "import sys; sys.exit(sys.version_info < (3, 10))" >nul 2>&1
        if errorlevel 1 (
            echo Install Python 3.10 or later, then run this file again.
            goto failed
        )
        python -m venv .venv || goto failed
    )
)

"%VENV_PYTHON%" -m django --version >nul 2>&1
if errorlevel 1 (
    "%VENV_PYTHON%" -m pip install --disable-pip-version-check -r requirements.txt || goto failed
)

"%VENV_PYTHON%" manage.py migrate --noinput || goto failed
echo Open http://127.0.0.1:8000/ if your browser does not open automatically.
echo Press Ctrl+C to stop EzCount.
start "" /b powershell.exe -NoProfile -Command "for ($i = 0; $i -lt 20; $i++) { try { $null = Invoke-WebRequest -UseBasicParsing -Uri 'http://127.0.0.1:8000/' -TimeoutSec 1; Start-Process 'http://127.0.0.1:8000/'; break } catch { Start-Sleep -Milliseconds 500 } }"
"%VENV_PYTHON%" manage.py runserver 127.0.0.1:8000 --noreload || goto failed
exit /b 0

:failed
echo.
echo EzCount could not start. See the message above.
pause
exit /b 1
