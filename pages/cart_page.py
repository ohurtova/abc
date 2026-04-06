from playwright.sync_api import expect
from playwright.sync_api import Page


class CartPage:
    def __init__(self, page: Page):
        self.page = page
        self.add_to_cart_btn = page.locator("button[title='Add to Cart']").first
        self.cart_total_item = page.locator("#entry_217825 .cart-item-total")
        self.success_message = page.locator(".alert-success")

    def add_first_product_to_cart(self):
        self.add_to_cart_btn.hover()
        self.add_to_cart_btn.click()

    def verify_success_message(self):
        expect(self.success_message).to_be_visible()
        expect(self.success_message).to_contain_text("Success: You have added")
