from playwright.sync_api import Page, expect


class Header:
    def __init__(self, page: Page):
        self.page = page
        # main_header
        self.search_input = page.locator("input[name='search']").first
        self.search_button = page.locator("button.type-text")
        self.compare_icon = page.locator("#entry_217823")
        self.wishlist_icon = page.locator("#entry_217824")
        self.cart_icon = page.locator("#entry_217825")
        # main_navigation
        """
            #TBD
        """
