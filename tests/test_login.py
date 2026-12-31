import re

from playwright.sync_api import Page, expect

from pages.login_page import LoginPage


def test_login(logged_in):
    expect(logged_in).to_have_url(re.compile("inventory"))
    expect(logged_in).to_have_title("Swag Labs")


def test_wrong_password(page: Page, users):
    login_page = LoginPage(page)
    login_page.open()
    login_page.login(users["wrong"]["username"], users["wrong"]["password"])
    expect(login_page.error).to_contain_text("do not match")
