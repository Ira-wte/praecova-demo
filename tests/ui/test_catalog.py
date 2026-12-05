"""UI layer: only the flows a customer would notice first if they broke."""
import pytest
from playwright.sync_api import expect

from pages import CatalogPage

pytestmark = pytest.mark.ui


@pytest.mark.smoke
def test_search_shows_only_matching_products(catalog: CatalogPage) -> None:
    catalog.search("pliers")

    expect(catalog.product_names.first).to_be_visible()
    for name in catalog.product_names.all_inner_texts():
        assert "pliers" in name.lower(), name


def test_sort_by_price_low_to_high(catalog: CatalogPage) -> None:
    catalog.sort_by("price,asc")

    expect(catalog.product_prices.first).to_be_visible()
    prices = catalog.prices()
    assert prices == sorted(prices), prices
