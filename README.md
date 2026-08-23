# OrangeHRM Test Automation Framework

Professional Scalable Test Automation Framework using Playwright + Pytest + Python

## Quick Start
```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
playwright install chromium
python -m pytest -m smoke -v
```

## Important: Parallel Execution
OrangeHRM demo site is VERY SLOW and cannot handle many parallel connections.
By default, tests run sequentially (NO parallel).

To run with limited parallel (2 workers max):
```bash
python -m pytest tests/ -n 2 -v
```

DO NOT use -n auto (it creates too many workers and crashes the site).

## Features
- 7 Modules (Login, PIM, Admin, Leave, Recruitment, Dashboard, Time)
- 42 Test Functions
- Page Object Model (POM)
- Auto Screenshots on Failure
- HTML Reports (Global + Per-Feature)
- Jenkins CI/CD Integration
- Retry on Failure (flaky tests)

## Generate HTML Report
```bash
python -m pytest tests/ --html=reports/html_reports/report_global.html --self-contained-html -v
```

## Run by Marker
```bash
python -m pytest -m smoke -v
python -m pytest -m regression -v
python -m pytest -m negative -v
```
## Lancer tous les tests
python -m pytest tests/ -v