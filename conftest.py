import re
from pathlib import Path

import pytest
from playwright.sync_api import Page

from config.settings import BASE_URL


@pytest.fixture
def app_page(page: Page) -> Page:
    """Open the sample site using pytest-playwright's built-in `page` fixture."""
    page.goto(BASE_URL, wait_until="domcontentloaded")
    return page


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if report.when != "call" or not report.failed:
        return
    page = item.funcargs.get("app_page")
    if not isinstance(page, Page) or page.is_closed():
        return
    output = Path("artifacts/screenshots")
    output.mkdir(parents=True, exist_ok=True)
    safe_name = re.sub(r"[^a-zA-Z0-9_-]+", "_", item.nodeid)
    try:
        page.screenshot(path=str(output / f"{safe_name}.png"), full_page=True)
    except Exception:
        pass  # Screenshot failure must not conceal the original test failure.
