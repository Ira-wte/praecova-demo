from playwright.sync_api import Page


class ProductPage:
    """Product details page, with the cart badge from the top bar."""

    def __init__(self, page: Page) -> None:
        self.page = page
        self.name = page.get_by_test_id("product-name")
        self.price = page.get_by_test_id("unit-price")
        self.quantity = page.get_by_test_id("quantity")
        self.add_to_cart_button = page.get_by_test_id("add-to-cart")
        self.cart_count = page.get_by_test_id("cart-quantity")
        self.notice = page.get_by_role("alert")

    def open(self, product_id: str) -> "ProductPage":
        self.page.goto(f"/product/{product_id}")
        self.name.wait_for()
        return self

    def add_to_cart(self, quantity: int = 1) -> None:
        self.quantity.fill(str(quantity))
        self.add_to_cart_button.click()
