from playwright.sync_api import Page


class TodoPage:
    URL = "https://demo.playwright.dev/todomvc"

    def __init__(self, page: Page):
        self.page = page
        self.input_box = page.get_by_placeholder("What needs to be done?")
        self.items = page.get_by_test_id("todo-item")
        self.toggle = page.get_by_role("checkbox", name="Toggle Todo")

    def open(self):
        self.page.goto(self.URL)

    def add(self, text):
        self.input_box.fill(text)
        self.input_box.press("Enter")

    def complete(self):
        self.toggle.check()
