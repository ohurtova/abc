import re

import pytest
from playwright.sync_api import Page, sync_playwright, expect

from pages.home_page import HomePage
from pages.register_page import RegisterPage


#@pytest.mark.parametrize("browser_context_args", [{"browser_name": "firefox"}])
def test_register_user(page: Page) -> None:
    register_page = RegisterPage(page)
    home_page = HomePage(page)

    users_data = {
        "first_name": "FN",
        "last_name": "LN",
        "email": "email@mail.com",
        "phone": "123456789",
        "password": "test",
    }

    home_page.navigate()
    register_page.navigate()
    register_page.register_user(users_data)





