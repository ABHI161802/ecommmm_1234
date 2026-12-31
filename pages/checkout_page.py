from playwright.sync_api import Page


class CheckoutPage:
    def __init__(self, page: Page):
        self.page = page
        self.success_message = page.get_by_text("Thank you for your order!")

    def checkout(self, first_name, last_name, zip_code):
        self.page.get_by_role("button", name="Checkout").click()
        self.page.get_by_placeholder("First Name").fill(first_name)
        self.page.get_by_placeholder("Last Name").fill(last_name)
        self.page.get_by_placeholder("Zip/Postal Code").fill(zip_code)
        self.page.get_by_role("button", name="Continue").click()
        self.page.get_by_role("button", name="Finish").click()
