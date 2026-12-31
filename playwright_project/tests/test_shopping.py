from playwright.sync_api import expect

from pages.checkout_page import CheckoutPage
from pages.inventory_page import InventoryPage


def test_add_to_cart(logged_in):
    inventory = InventoryPage(logged_in)
    inventory.add_backpack_to_cart()
    expect(inventory.cart_badge).to_have_text("1")


def test_sort_price(logged_in):
    inventory = InventoryPage(logged_in)
    inventory.sort_by("lohi")
    prices = inventory.prices()
    assert prices == sorted(prices)


def test_checkout(logged_in):
    inventory = InventoryPage(logged_in)
    inventory.add_backpack_to_cart()
    inventory.open_cart()
    checkout = CheckoutPage(logged_in)
    checkout.checkout("Test", "User", "281001")
    expect(checkout.success_message).to_be_visible()
