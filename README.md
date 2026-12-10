# Python Playwright Pytest UI Automation

A small **independent practice project** demonstrating UI testing of the public [Sauce Demo](https://www.saucedemo.com/) sample application. This is a portfolio demo, **not code from an employer or a claim of production framework ownership**.

## What it demonstrates
- Python + Pytest + Playwright (`pytest-playwright`)
- Page Object Model (POM): login, inventory, shopping cart
- Positive and negative tests, smoke/regression markers
- Fixture-provided browser page, assertions, screenshots on failures
- Headless/headed runs and an optional GitHub Actions workflow

## Files
- `pages/`: reusable page actions and locators
- `tests/`: actual test scenarios
- `conftest.py`: app URL and failure-screenshot hook
- `config/settings.py`: environment URL setting
- `pytest.ini`: named markers
- `requirements.txt`: Python dependencies
- `.github/workflows/ui-tests.yml`: optional CI demo (GitHub Actions, **not Jenkins**)

## Set up and run
Use Python 3.11+ and a terminal in this repository folder.

```bash
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
python -m playwright install chromium
python -m pytest -m smoke -v --browser chromium
python -m pytest -m regression -v --browser chromium
```

Run visibly in a local browser with `python -m pytest -m smoke -v --headed --browser chromium`.

To use another deployment URL, set `BASE_URL` in your terminal before running. The default is the *public demonstration website*. Tests should only run against websites you are authorized to test.

The public sample provides demo credentials (`standard_user` / `secret_sauce`). Never store real company secrets in this repository.

## Sample test cases
| ID | Test | Expected | Marker |
|---|---|---|---|
| UI-01 | Sign in with demo user | Inventory page opens | smoke, regression |
| UI-02 | Sign in with invalid password | Error message is visible | regression |
| UI-03 | Add an item to cart | Cart shows item and badge 1 | smoke, regression |
| UI-04 | Remove an item from cart | Cart becomes empty | regression |

## Notes
- The target demo website may change; selectors are maintained in `pages/`.
- Failure screenshots are saved under `artifacts/screenshots/` (git-ignored).
- GitHub Actions is provided as an **optional learning example**, and does not imply Jenkins pipeline setup experience.
- This repository is an independent, runnable example; no private company test data is included.
