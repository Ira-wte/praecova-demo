"""Shared fixtures: API client, test data from the API, and page objects."""
from typing import Iterator

import pytest
from playwright.sync_api import APIRequestContext, Page, Playwright

import settings
from pages import CatalogPage, ProductPage


@pytest.fixture(scope="session")
def base_url() -> str:
    """Base URL for page.goto("/..."), used by pytest-playwright."""
    return settings.UI_URL


@pytest.fixture(scope="session", autouse=True)
def _test_id_attribute(playwright: Playwright) -> None:
    """The shop marks elements with data-test, so get_by_test_id() uses it."""
    playwright.selectors.set_test_id_attribute("data-test")


@pytest.fixture(scope="session")
def api(playwright: Playwright) -> Iterator[APIRequestContext]:
    context = playwright.request.new_context(
        base_url=settings.API_URL,
        extra_http_headers={"Accept": "application/json"},
    )
    yield context
    context.dispose()


@pytest.fixture(scope="session")
def product_in_stock(api: APIRequestContext) -> dict:
    """Test data comes from the API, not from IDs hard-coded in the tests."""
    response = api.get("/products", params={"page": 1})
    assert response.ok, response.status
    products = [p for p in response.json()["data"] if p["in_stock"] and not p["is_rental"]]
    assert products, "No product in stock on the first page: test data changed"
    return products[0]


@pytest.fixture
def catalog(page: Page) -> CatalogPage:
    return CatalogPage(page).open()


@pytest.fixture
def product_page(page: Page) -> ProductPage:
    return ProductPage(page)
