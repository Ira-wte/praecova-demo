"""API layer: fast, no browser. These run first and catch most data bugs."""
import pytest
from playwright.sync_api import APIRequestContext

pytestmark = pytest.mark.api

PRODUCT_FIELDS = {"id", "name", "price", "in_stock", "is_rental", "category", "brand"}


@pytest.mark.smoke
def test_product_list_is_paginated(api: APIRequestContext) -> None:
    response = api.get("/products", params={"page": 1})

    assert response.status == 200
    body = response.json()
    assert body["current_page"] == 1
    assert 0 < len(body["data"]) <= body["per_page"]
    assert body["total"] >= len(body["data"])


def test_every_product_has_the_fields_the_shop_needs(api: APIRequestContext) -> None:
    products = api.get("/products", params={"page": 1}).json()["data"]

    for product in products:
        missing = PRODUCT_FIELDS - product.keys()
        assert not missing, f"{product.get('name')}: missing {missing}"
        assert product["price"] > 0, f"{product['name']}: price {product['price']}"


@pytest.mark.parametrize("term", ["pliers", "hammer", "saw"])
def test_search_returns_only_matching_products(api: APIRequestContext, term: str) -> None:
    body = api.get("/products/search", params={"q": term}).json()

    assert body["total"] > 0
    names = [p["name"] for p in body["data"]]
    assert all(term in name.lower() for name in names), names


def test_search_with_no_match_returns_empty_list(api: APIRequestContext) -> None:
    response = api.get("/products/search", params={"q": "no-such-tool-xyz"})

    assert response.status == 200
    assert response.json()["total"] == 0
    assert response.json()["data"] == []


def test_sort_by_price_ascending(api: APIRequestContext) -> None:
    products = api.get("/products", params={"sort": "price,asc", "page": 1}).json()["data"]

    prices = [p["price"] for p in products]
    assert prices == sorted(prices)


def test_unknown_product_returns_404(api: APIRequestContext) -> None:
    assert api.get("/products/does-not-exist").status == 404
