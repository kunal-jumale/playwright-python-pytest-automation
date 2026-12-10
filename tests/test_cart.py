import pytest
from playwright.sync_api import expect

from config.settings import DEMO_USERNAME, DEMO_PASSWORD
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage


@pytest.mark.smoke
@pytest.mark.regression
def test_add_backpack_to_cart(app_page):
    LoginPage(app_page).login(DEMO_USERNAME, DEMO_PASSWORD)
    inventory = InventoryPage(app_page)
    inventory.add_backpack_to_cart()
    expect(inventory.cart_badge).to_have_text("1")
    inventory.open_cart()
    expect(CartPage(app_page).cart_items).to_have_count(1)


@pytest.mark.regression
def test_remove_backpack_from_cart(app_page):
    LoginPage(app_page).login(DEMO_USERNAME, DEMO_PASSWORD)
    inventory = InventoryPage(app_page)
    inventory.add_backpack_to_cart()
    inventory.open_cart()
    cart = CartPage(app_page)
    cart.remove_backpack.click()
    expect(cart.cart_items).to_have_count(0)
    expect(cart.cart_badge).to_have_count(0)
