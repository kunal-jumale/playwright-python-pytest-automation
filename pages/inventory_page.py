from playwright.sync_api import Page


class InventoryPage:
    def __init__(self, page: Page):
        self.page = page
        self.heading = page.locator('[data-test="title"]')
        self.add_backpack = page.locator('[data-test="add-to-cart-sauce-labs-backpack"]')
        self.cart_link = page.locator('[data-test="shopping-cart-link"]')
        self.cart_badge = page.locator('[data-test="shopping-cart-badge"]')

    def add_backpack_to_cart(self) -> None:
        self.add_backpack.click()

    def open_cart(self) -> None:
        self.cart_link.click()
