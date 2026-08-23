# OrangeHRM Test Automation - PowerShell Runner
$ErrorActionPreference = "Stop"

Write-Host "==========================================" -ForegroundColor Cyan
Write-Host "   OrangeHRM Test Automation Framework" -ForegroundColor Cyan
Write-Host "==========================================" -ForegroundColor Cyan

# Create venv if not exists
if (-not (Test-Path "venv\Scripts\Activate.ps1")) {
    Write-Host "[INFO] Creating virtual environment..." -ForegroundColor Yellow
    python -m venv venv
}

Write-Host "[INFO] Activating virtual environment..." -ForegroundColor Green
.env\Scripts\Activate.ps1

Write-Host "[INFO] Installing dependencies..." -ForegroundColor Green
pip install -q -r requirements.txt

Write-Host "[INFO] Installing Playwright browsers..." -ForegroundColor Green
playwright install chromium

Write-Host ""
Write-Host "==========================================" -ForegroundColor Cyan
Write-Host "   Choose test execution mode:" -ForegroundColor Cyan
Write-Host "==========================================" -ForegroundColor Cyan
Write-Host "   1 - Smoke tests (fast)" -ForegroundColor White
Write-Host "   2 - All tests" -ForegroundColor White
Write-Host "   3 - All tests + HTML report" -ForegroundColor White
Write-Host "   4 - Parallel execution (fastest)" -ForegroundColor White
Write-Host "   5 - Login tests only" -ForegroundColor White
Write-Host "   6 - PIM tests only" -ForegroundColor White
Write-Host "   7 - Generate all reports" -ForegroundColor White
Write-Host "==========================================" -ForegroundColor Cyan

$choice = Read-Host "Enter your choice (1-7)"

switch ($choice) {
    "1" { Write-Host "[RUN] Smoke tests..." -ForegroundColor Magenta; python -m pytest -m smoke -v }
    "2" { Write-Host "[RUN] All tests..." -ForegroundColor Magenta; python -m pytest tests/ -v }
    "3" { Write-Host "[RUN] All tests with HTML report..." -ForegroundColor Magenta; python -m pytest tests/ --html=reports/html_reports/report_global.html --self-contained-html -v }
    "4" { Write-Host "[RUN] Parallel execution..." -ForegroundColor Magenta; python -m pytest tests/ -n 4 --reruns 2 -v }
    "5" { Write-Host "[RUN] Login tests..." -ForegroundColor Magenta; python -m pytest tests/test_login/ -v }
    "6" { Write-Host "[RUN] PIM tests..." -ForegroundColor Magenta; python -m pytest tests/test_pim/ -v }
    "7" { Write-Host "[RUN] Generating all reports..." -ForegroundColor Magenta; python utils/report_generator.py }
    default { Write-Host "[ERROR] Invalid choice!" -ForegroundColor Red }
}

Write-Host ""
Write-Host "[DONE] Execution completed!" -ForegroundColor Green
