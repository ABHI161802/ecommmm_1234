from playwright.sync_api import Page, expect

from pages.herokuapp_page import HerokuAppPage


def test_dropdown(page: Page):
    app = HerokuAppPage(page)
    app.open("dropdown")
    app.dropdown.select_option("2")
    expect(app.dropdown).to_have_value("2")


def test_confirm_popup(page: Page):
    app = HerokuAppPage(page)
    app.open("javascript_alerts")
    app.accept_confirm()
    expect(app.result).to_have_text("You clicked: Ok")


def test_dynamic_loading(page: Page):
    app = HerokuAppPage(page)
    app.open("dynamic_loading/2")
    app.start_loading()
    expect(app.loaded_text).to_be_visible(timeout=10000)


def test_upload(page: Page, tmp_path):
    file = tmp_path / "sample.txt"
    file.write_text("practice")
    app = HerokuAppPage(page)
    app.open("upload")
    app.upload(file)
    expect(app.uploaded_files).to_have_text("sample.txt")
