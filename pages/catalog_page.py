from urllib.parse import urlparse

from playwright.sync_api import Locator, Page, Response


def _is_product_list(response: Response) -> bool:
    return urlparse(response.url).path == "/products"


class CatalogPage:
    """Home page of the shop: product grid, search and sorting."""

    def __init__(self, page: Page) -> None:
        self.page = page
        self.search_input = page.get_by_test_id("search-query")
        self.search_button = page.get_by_test_id("search-submit")
        self.sort_select = page.get_by_test_id("sort")
        self.product_names: Locator = page.get_by_test_id("product-name")
        self.product_prices: Locator = page.get_by_test_id("product-price")

    def open(self) -> "CatalogPage":
        self.page.goto("/")
        self.product_names.first.wait_for()
        return self

    def search(self, text: str) -> None:
        self.search_input.fill(text)
        with self.page.expect_response(lambda r: "/products/search" in r.url):
            self.search_button.click()

    def sort_by(self, value: str) -> None:
        with self.page.expect_response(_is_product_list):
            self.sort_select.select_option(value)

    def prices(self) -> list[float]:
        return [float(t.replace("$", "")) for t in self.product_prices.all_inner_texts()]
