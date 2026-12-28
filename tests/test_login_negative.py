
import allure

from pages.login_page import LoginPage


@allure.feature("Autenticación")
@allure.story("Rechazo de credenciales incorrectas")
def test_login_invalid_credentials(page):

    login = LoginPage(page)

    with allure.step("Abrir la página de inicio de sesión"):
        login.open()

    with allure.step("Ingresar credenciales incorrectas"):
        login.enter_credentials(
            "usuario_incorrecto@example.com",
            "PasswordIncorrecta123"
        )

    with allure.step("Intentar iniciar sesión"):
        login.click_login()

    with allure.step("Validar el mensaje de credenciales incorrectas"):
        assert login.validate_invalid_credentials(), (
            "No se mostró el mensaje de credenciales incorrectas"
        )

    with allure.step("Verificar que el usuario permanezca sin autenticar"):
        assert not page.get_by_text(
            "Logged in as",
            exact=False
        ).is_visible(), (
            "El usuario no debería iniciar sesión con credenciales incorrectas"
        )
