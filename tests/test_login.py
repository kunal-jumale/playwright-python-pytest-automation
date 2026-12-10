import pytest
from playwright.sync_api import expect

from config.settings import DEMO_USERNAME, DEMO_PASSWORD
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage


@pytest.mark.smoke
@pytest.mark.regression
def test_valid_login_opens_inventory(app_page):
    LoginPage(app_page).login(DEMO_USERNAME, DEMO_PASSWORD)
    expect(InventoryPage(app_page).heading).to_have_text("Products")


@pytest.mark.regression
def test_invalid_password_shows_error(app_page):
    login = LoginPage(app_page)
    login.login(DEMO_USERNAME, "invalid-password")
    expect(login.error).to_contain_text("Username and password do not match")
