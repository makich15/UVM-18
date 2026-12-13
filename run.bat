@echo off
setlocal
cd /d "%~dp0"
set "PYTHONPATH=%CD%\src"

echo Running project tests...
where py >nul 2>nul
if %ERRORLEVEL% EQU 0 (
    py -3 -m unittest discover -s tests -v
) else (
    where python >nul 2>nul
    if errorlevel 1 (
        echo ERROR: Python 3 was not found. Install Python and add it to PATH.
        echo https://www.python.org/downloads/windows/
        pause
        exit /b 1
    )
    python -m unittest discover -s tests -v
)
set "RESULT=%ERRORLEVEL%"
if "%RESULT%"=="0" (
    echo.
    echo All tests passed.
) else (
    echo.
    echo Some tests failed. See the messages above.
)
pause
exit /b %RESULT%
