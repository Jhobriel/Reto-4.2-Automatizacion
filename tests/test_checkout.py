
import os

import allure

from pages.login_page import LoginPage
from pages.products_page import ProductsPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage


@allure.feature("Proceso de compra")
@allure.story("Compra exitosa de dos productos")
def test_complete_purchase(page):

    email = os.getenv("QA_LOGIN_EMAIL")
    password = os.getenv("QA_LOGIN_PASSWORD")

    assert email, "No se configuró QA_LOGIN_EMAIL"
    assert password, "No se configuró QA_LOGIN_PASSWORD"

    payment_data = {
        "name": "QA Automation",
        "card_number": "4111111111111111",
        "cvc": "123",
        "expiry_month": "12",
        "expiry_year": "2030"
    }

    login = LoginPage(page)
    products = ProductsPage(page)
    cart = CartPage(page)
    checkout = CheckoutPage(page)

    with allure.step("Iniciar sesión"):
        login.open()
        login.enter_credentials(email, password)
        login.click_login()

        assert page.get_by_text(
            "Logged in as Deadpool"
        ).is_visible()

    with allure.step("Limpiar el carrito"):
        cart.open()
        cart.clear_cart()

        assert cart.get_products_count() == 0

    with allure.step("Agregar el primer producto"):
        products.open()
        products.add_first_product()

    with allure.step("Agregar el segundo producto"):
        products.add_second_product()

    with allure.step("Validar los productos del carrito"):
        cart.open()

        assert cart.get_products_count() == 2

        assert cart.get_product_quantity(
            cart.product_1
        ) == "1"

        assert cart.get_product_quantity(
            cart.product_2
        ) == "1"

    with allure.step("Verificar el total de compra"):
        first_price = int(
            cart.get_product_total(cart.product_1)
            .replace("Rs.", "").strip()
        )

        second_price = int(
            cart.get_product_total(cart.product_2)
            .replace("Rs.", "").strip()
        )

        expected_total = 2299

        assert first_price + second_price == expected_total

    with allure.step("Continuar al checkout"):
        checkout.place_order()

        assert page.url.endswith("/checkout")

    with allure.step("Acceder al formulario de pago"):
        checkout.place_order()

        assert page.url.endswith("/payment")

    with allure.step("Completar los datos de pago"):
        checkout.complete_payment(payment_data)

    with allure.step("Confirmar el pago"):
        checkout.confirm_payment()

    with allure.step("Validar la confirmación del pedido"):
        expected_url = (
            f"https://automationexercise.com/payment_done/{expected_total}"
        )

        assert page.url == expected_url

        assert checkout.validate_order_confirmation()
