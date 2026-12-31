import base64
import json
import os
from pathlib import Path

import pytest
from pytest_html import extras
from dotenv import load_dotenv
from playwright.sync_api import Page

from pages.login_page import LoginPage

load_dotenv()


@pytest.fixture(scope="session")
def users():
    path = Path(__file__).parent / "data" / "users.json"
    return json.loads(path.read_text())


@pytest.fixture
def logged_in(page: Page, users):
    login_page = LoginPage(page)
    login_page.open()
    login_page.login(
        os.getenv("SAUCE_USER", users["standard"]["username"]),
        os.getenv("SAUCE_PASSWORD", "secret_sauce"),  # public demo password
    )
    return page


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Add a screenshot to the HTML report when a test fails."""
    outcome = yield
    report = outcome.get_result()
    page = item.funcargs.get("page")
    if report.when == "call" and report.failed and page:
        image = base64.b64encode(page.screenshot()).decode()
        report.extras = getattr(report, "extras", []) + [extras.png(image)]
