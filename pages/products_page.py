
from playwright.sync_api import Page


class ProductsPage:

    def __init__(self, page: Page):
        self.page = page

        # Botones Add to cart de la capa superpuesta
        self.product_1_button = page.locator(
            '.product-overlay a[data-product-id="28"].add-to-cart'
        )

        self.product_2_button = page.locator(
            '.product-overlay a[data-product-id="29"].add-to-cart'
        )

        # Tarjetas que contienen cada producto
        self.product_1_card = page.locator(
            ".product-image-wrapper"
        ).filter(
            has=page.locator(
                '.product-overlay a[data-product-id="28"]'
            )
        )

        self.product_2_card = page.locator(
            ".product-image-wrapper"
        ).filter(
            has=page.locator(
                '.product-overlay a[data-product-id="29"]'
            )
        )

        self.continue_shopping_button = page.locator(
            'button[data-dismiss="modal"]'
        )

    def open(self):
        self.page.goto("https://automationexercise.com/products")

    def add_first_product(self):
        self.product_1_card.hover()
        self.product_1_button.click()
        self.continue_shopping_button.click()

    def add_second_product(self):
        self.product_2_card.hover()
        self.product_2_button.click()
        self.continue_shopping_button.click()
