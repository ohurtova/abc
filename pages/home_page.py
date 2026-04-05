from playwright.sync_api import Page, expect
from pages import Header


class HomePage:
    def __init__(self, page: Page):
        self.page = page
        self.header = Header(page)

    def navigate(self):
        self.page.goto("/")

    def search_for_product(self, product_name: str):
        self.header.search_input.fill(product_name)
        self.header.search_button.click()
        expect(self.page).not_to_have_title('Search')
