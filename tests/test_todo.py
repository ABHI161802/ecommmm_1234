import re

from playwright.sync_api import Page, expect

from pages.todo_page import TodoPage


def test_todo(page: Page):
    todo = TodoPage(page)
    todo.open()
    todo.add("Learn Playwright")
    todo.complete()
    expect(todo.items).to_have_class(re.compile("completed"))
