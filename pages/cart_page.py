
from playwright.sync_api import Page


class CartPage:

    def __init__(self, page: Page):
        self.page = page

        self.cart_container = page.locator("#cart_info")

        self.product_1 = page.locator("tr#product-28")
        self.product_2 = page.locator("tr#product-29")

        self.checkout_button = page.locator("a.check_out")

        self.delete_buttons = page.locator(
            "a.cart_quantity_delete"
        )

    def open(self):
        self.page.goto("https://automationexercise.com/view_cart")

    def clear_cart(self):
        while self.delete_buttons.count() > 0:
            self.delete_buttons.first.click()
            self.page.wait_for_timeout(500)

    def get_product_name(self, product):
        return product.locator(
            "td.cart_description h4 a"
        ).inner_text()

    def get_product_price(self, product):
        return product.locator(
            "td.cart_price p"
        ).inner_text()

    def get_product_quantity(self, product):
        return product.locator(
            "td.cart_quantity button"
        ).inner_text()

    def get_product_total(self, product):
        return product.locator(
            "td.cart_total p.cart_total_price"
        ).inner_text()

    def get_products_count(self):
        return self.cart_container.locator(
            "tbody tr[id^='product-']"
        ).count()

    def proceed_to_checkout(self):
        self.checkout_button.click()
