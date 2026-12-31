from playwright.sync_api import Page


class InventoryPage:
    def __init__(self, page: Page):
        self.page = page
        self.add_backpack = page.locator("[data-test='add-to-cart-sauce-labs-backpack']")
        self.cart_badge = page.locator(".shopping_cart_badge")
        self.cart_link = page.locator(".shopping_cart_link")
        self.sort_dropdown = page.locator("[data-test='product-sort-container']")
        self.price_labels = page.locator(".inventory_item_price")

    def add_backpack_to_cart(self):
        self.add_backpack.click()

    def open_cart(self):
        self.cart_link.click()

    def sort_by(self, value):
        self.sort_dropdown.select_option(value)

    def prices(self):
        return [float(t.replace("$", "")) for t in self.price_labels.all_inner_texts()]
