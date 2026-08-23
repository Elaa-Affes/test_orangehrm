@echo off
echo ==========================================
echo   OrangeHRM Test Automation Framework
echo ==========================================
echo.

REM Check if venv exists
if not exist "venv\Scripts\activate.bat" (
    echo [INFO] Creating virtual environment...
    python -m venv venv
)

echo [INFO] Activating virtual environment...
call venv\Scripts\activate.bat

echo [INFO] Installing dependencies...
pip install -q -r requirements.txt

echo [INFO] Installing Playwright browsers...
playwright install chromium

echo.
echo ==========================================
echo   Choose test execution mode:
echo ==========================================
echo   1 - Smoke tests (fast)
echo   2 - All tests
echo   3 - All tests + HTML report
echo   4 - Parallel execution (fastest)
echo   5 - Specific feature (Login)
echo   6 - Specific feature (PIM)
echo   7 - Generate all reports
echo ==========================================
set /p choice="Enter your choice (1-7): "

if "%choice%"=="1" (
    echo [RUN] Smoke tests...
    python -m pytest -m smoke -v
) else if "%choice%"=="2" (
    echo [RUN] All tests...
    python -m pytest tests/ -v
) else if "%choice%"=="3" (
    echo [RUN] All tests with HTML report...
    python -m pytest tests/ --html=reports/html_reports/report_global.html --self-contained-html -v
) else if "%choice%"=="4" (
    echo [RUN] Parallel execution...
    python -m pytest tests/ -n 4 --reruns 2 -v
) else if "%choice%"=="5" (
    echo [RUN] Login tests...
    python -m pytest tests/test_login/ -v
) else if "%choice%"=="6" (
    echo [RUN] PIM tests...
    python -m pytest tests/test_pim/ -v
) else if "%choice%"=="7" (
    echo [RUN] Generating all reports...
    python utils/report_generator.py
) else (
    echo [ERROR] Invalid choice!
)

echo.
echo [DONE] Press any key to exit...
pause > nul
