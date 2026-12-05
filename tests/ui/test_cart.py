import pytest
from playwright.sync_api import expect

from pages import ProductPage

pytestmark = pytest.mark.ui


@pytest.mark.smoke
def test_add_product_to_cart_updates_the_badge(product_page: ProductPage, product_in_stock: dict) -> None:
    product_page.open(product_in_stock["id"])
    expect(product_page.name).to_have_text(product_in_stock["name"])

    product_page.add_to_cart(quantity=2)

    expect(product_page.notice).to_contain_text("added to shopping cart")
    expect(product_page.cart_count).to_have_text("2")
