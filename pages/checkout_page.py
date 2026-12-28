
from playwright.sync_api import Page, expect


class CheckoutPage:

    def __init__(self, page: Page):
        self.page = page

        # Botones del proceso de compra
        self.place_order_button = page.locator("a.check_out")

        # Campos del formulario de pago
        self.name_on_card = page.locator(
            '[data-qa="name-on-card"]'
        )

        self.card_number = page.locator(
            '[data-qa="card-number"]'
        )

        self.cvc = page.locator(
            '[data-qa="cvc"]'
        )

        self.expiry_month = page.locator(
            '[data-qa="expiry-month"]'
        )

        self.expiry_year = page.locator(
            '[data-qa="expiry-year"]'
        )

        self.pay_button = page.locator(
            '[data-qa="pay-button"]'
        )

        # Mensaje de la página /payment
        self.payment_success_message = page.get_by_text(
            "Your order has been placed successfully!",
            exact=False
        )

        # Mensajes de confirmación final
        self.order_placed_message = page.get_by_role(
            "heading",
            name="Order Placed!",
            exact=True
        )

        self.order_confirmation_message = page.get_by_text(
            "Congratulations! Your order has been confirmed!",
            exact=True
        )

    def place_order(self):
        self.place_order_button.click()

    def complete_payment(self, payment_data):
        self.name_on_card.fill(payment_data["name"])
        self.card_number.fill(payment_data["card_number"])
        self.cvc.fill(payment_data["cvc"])
        self.expiry_month.fill(payment_data["expiry_month"])
        self.expiry_year.fill(payment_data["expiry_year"])

    def confirm_payment(self):
        self.pay_button.click()

    def validate_payment_success(self):
        expect(
            self.payment_success_message
        ).to_be_visible(timeout=10000)

        return True

    def validate_order_confirmation(self):
        expect(
            self.order_placed_message
        ).to_be_visible(timeout=10000)

        expect(
            self.order_confirmation_message
        ).to_be_visible(timeout=10000)

        return True
