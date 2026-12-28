
from playwright.sync_api import Page


class SignupPage:

    def __init__(self, page: Page):
        self.page = page

        # Localizadores del formulario inicial
        self.name_input = page.locator('[data-qa="signup-name"]')
        self.email_input = page.locator('[data-qa="signup-email"]')
        self.signup_button = page.locator('[data-qa="signup-button"]')

    def open(self):
        self.page.goto("https://automationexercise.com/login")

    def enter_signup_data(self, name, email):
        self.name_input.fill(name)
        self.email_input.fill(email)

    def click_signup(self):
        self.signup_button.click()
