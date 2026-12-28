
import uuid

import allure
from pages.signup_page import SignupPage


def generate_user_data():
    """Genera datos únicos para cada registro."""
    unique_id = uuid.uuid4().hex[:10]

    return {
        "name": f"QA Automation {unique_id}",
        "email": f"qa_{unique_id}@example.com"
    }


@allure.feature("Registro de usuarios")
@allure.story("Diligenciamiento del formulario de registro")
def test_signup_form_loads(page):
    user = generate_user_data()

    signup = SignupPage(page)

    with allure.step("Abrir la página de registro"):
        signup.open()

    with allure.step("Ingresar nombre y correo únicos"):
        signup.enter_signup_data(
            user["name"],
            user["email"]
        )

    with allure.step("Validar los datos ingresados"):
        assert signup.name_input.input_value() == user["name"]
        assert signup.email_input.input_value() == user["email"]
