from playwright.sync_api import Page, expect

class RegisterPage:
    def __init__(self, page: Page):
        self.page = page
        self.url = "index.php?route=account/register"

        self.first_name = page.locator("#input-firstname")
        self.last_name = page.locator("#input-lastname")
        self.email = page.locator("#input-email")
        self.telephone = page.locator("#input-telephone")
        self.password = page.locator("#input-password")
        self.confirm_password = page.locator("#input-confirm")
        self.agree_checkbox = page.locator("label[for='input-agree']")
        self.continue_button = page.locator("input[value='Continue']")

    def navigate(self):
        self.page.goto(f"/{self.url}")

    def register_user(self, user_data: dict):
        self.first_name.fill(user_data["first_name"])
        self.last_name.fill(user_data["last_name"])
        self.email.fill(user_data["email"])
        self.telephone.fill(user_data["phone"])
        self.password.fill(user_data["password"])
        self.confirm_password.fill(user_data["password"])
        self.agree_checkbox.click()
        self.continue_button.click()
        # expect
