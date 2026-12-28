
import os

import allure

from pages.login_page import LoginPage
from pages.products_page import ProductsPage
from pages.cart_page import CartPage


@allure.feature("Carrito de compras")
@allure.story("Agregar dos productos y validar el total")
def test_add_two_products_and_validate_cart(page):

    email = os.getenv("QA_LOGIN_EMAIL")
    password = os.getenv("QA_LOGIN_PASSWORD")

    assert email, "No se configuró QA_LOGIN_EMAIL"
    assert password, "No se configuró QA_LOGIN_PASSWORD"

    login = LoginPage(page)
    products = ProductsPage(page)
    cart = CartPage(page)

    with allure.step("Iniciar sesión con el usuario de prueba"):
        login.open()
        login.enter_credentials(email, password)
        login.click_login()

        assert page.get_by_text(
            "Logged in as Deadpool"
        ).is_visible()

    with allure.step("Limpiar productos de ejecuciones anteriores"):
        cart.open()
        cart.clear_cart()

        assert cart.get_products_count() == 0

    with allure.step("Agregar el primer producto"):
        products.open()
        products.add_first_product()

    with allure.step("Agregar el segundo producto"):
        products.add_second_product()

    with allure.step("Abrir el carrito"):
        cart.open()

    with allure.step("Verificar que existan dos productos"):
        assert cart.get_products_count() == 2

    with allure.step("Validar el primer producto"):
        assert cart.get_product_name(
            cart.product_1
        ) == "Pure Cotton V-Neck T-Shirt"

        assert cart.get_product_price(
            cart.product_1
        ) == "Rs. 1299"

        assert cart.get_product_quantity(
            cart.product_1
        ) == "1"

    with allure.step("Validar el segundo producto"):
        assert cart.get_product_name(
            cart.product_2
        ) == "Green Side Placket Detail T-Shirt"

        assert cart.get_product_price(
            cart.product_2
        ) == "Rs. 1000"

        assert cart.get_product_quantity(
            cart.product_2
        ) == "1"

    with allure.step("Validar la suma de los productos"):
        first_price = int(
            cart.get_product_total(cart.product_1)
            .replace("Rs.", "").strip()
        )

        second_price = int(
            cart.get_product_total(cart.product_2)
            .replace("Rs.", "").strip()
        )

        total = first_price + second_price

        assert total == 2299, (
            f"Total incorrecto. Esperado: 2299. Obtenido: {total}"
        )
