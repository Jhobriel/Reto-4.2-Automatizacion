
from playwright.sync_api import Page


class LoginPage:

    def __init__(self, page: Page):
        self.page = page

        # Campos de inicio de sesión
        self.email_input = page.locator(
            '[data-qa="login-email"]'
        )

        self.password_input = page.locator(
            '[data-qa="login-password"]'
        )

        self.login_button = page.locator(
            '[data-qa="login-button"]'
        )

        # Mensaje de credenciales incorrectas
        self.invalid_credentials_message = page.get_by_text(
            "Your email or password is incorrect!",
            exact=True
        )

    def open(self):
        self.page.goto("https://automationexercise.com/login")

    def enter_credentials(self, email, password):
        self.email_input.fill(email)
        self.password_input.fill(password)

    def click_login(self):
        self.login_button.click()

    def validate_invalid_credentials(self):
        return self.invalid_credentials_message.is_visible()
