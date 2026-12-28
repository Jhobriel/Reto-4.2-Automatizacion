
import os

import allure
from pages.login_page import LoginPage


@allure.feature("Autenticación")
@allure.story("Inicio de sesión exitoso")
def test_login_success(page):

    email = os.getenv("QA_LOGIN_EMAIL")
    password = os.getenv("QA_LOGIN_PASSWORD")

    assert email, "No se configuró QA_LOGIN_EMAIL"
    assert password, "No se configuró QA_LOGIN_PASSWORD"

    login = LoginPage(page)

    with allure.step("Abrir la página de inicio de sesión"):
        login.open()

    with allure.step("Ingresar las credenciales del usuario"):
        login.enter_credentials(email, password)

    with allure.step("Ejecutar el inicio de sesión"):
        login.click_login()

    with allure.step("Validar que el usuario inició sesión"):
        assert page.get_by_text(
            f"Logged in as {email.split('@')[0]}"
        ).is_visible()
