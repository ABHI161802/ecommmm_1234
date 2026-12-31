from playwright.sync_api import Page


class HerokuAppPage:
    URL = "https://the-internet.herokuapp.com"

    def __init__(self, page: Page):
        self.page = page
        self.dropdown = page.locator("#dropdown")
        self.result = page.locator("#result")
        self.loaded_text = page.get_by_text("Hello World!")
        self.uploaded_files = page.locator("#uploaded-files")

    def open(self, path):
        self.page.goto(f"{self.URL}/{path}")

    def accept_confirm(self):
        self.page.once("dialog", lambda dialog: dialog.accept())
        self.page.get_by_role("button", name="Click for JS Confirm").click()

    def start_loading(self):
        self.page.get_by_role("button", name="Start").click()

    def upload(self, file):
        self.page.locator("#file-upload").set_input_files(file)
        self.page.locator("#file-submit").click()
