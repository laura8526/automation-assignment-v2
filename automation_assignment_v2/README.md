# UI Automation Assignment — Selenium + Python

This repository is headless-by-default Selenium automation solution for:
https://practice.automationtesting.in/

## Structure
- `pages/` — Page Object Model classes
- `tests/` — Positive & negative test suites
- `utils/` — helper utilities for waits and test data
- `conftest.py` — pytest fixtures (browser setup, base_url)
- `.github/workflows/ci.yml` — GitHub Actions workflow
- `run_tests.sh` — helper script to run tests locally
- `test_cases.md` — Detailed test cases (positive & negative)

## How to run locally
1. Clone repository.
2. Create and activate virtualenv:
   ```bash
   python -m venv venv
   source venv/bin/activate   # Windows: venv\Scripts\activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Run full test suite (headless by default):
   ```bash
   pytest -n auto --html=report.html --self-contained-html -q
   ```
   To run with a visible browser (non-headless):
   ```bash
   HEADLESS=false pytest tests/test_auth.py -q
   ```

## CI (GitHub Actions)
- The workflow runs on push/pull_request, sets up Python, installs dependencies, runs tests headless,
  and uploads the HTML report as an artifact. See `.github/workflows/ci.yml` for details.

## Notes & Maintenance
- The automation uses `webdriver-manager` to install the appropriate ChromeDriver.
- Selectors were chosen to be stable; if the AUT changes, update POMs in `pages/` accordingly.
