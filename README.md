# Praecova demo framework

A small, real test framework in **Playwright + pytest**, written the way Praecova sets one up for a client. It tests [Toolshop](https://practicesoftwaretesting.com), a public practice shop by Roy de Kleijn.

The same framework in TypeScript: [praecova-demo-ts](https://github.com/Ira-wte/praecova-demo-ts). See [Same thing in Python and TypeScript](#same-thing-in-python-and-typescript).

11 tests, about 5 seconds locally. Small on purpose: this is the skeleton a team grows, not a coverage number.

## What it shows

| Practice | Where |
|---|---|
| **Test pyramid.** Most checks hit the API; the browser only checks flows a customer would notice | `tests/api/`, `tests/ui/` |
| **API before UI in CI.** If the API is broken, no browser time is spent | `.github/workflows/tests.yml` |
| **Test data from the API**, not IDs hard-coded in tests | `product_in_stock` in `conftest.py` |
| **Page objects** that hold locators and actions, never assertions | `pages/` |
| **Stable locators**: `data-test` attributes, not CSS paths or text | `get_by_test_id()` |
| **No sleeps, no retries.** Tests wait for the network response or use web-first assertions. A flaky test gets fixed, not re-run | `pages/catalog_page.py` |
| **A smoke set** that must pass before a merge | `pytest -m smoke` |
| **Traces and screenshots** kept only for failures | CI `ui` job |
| **One place for environments** | `settings.py`, `UI_URL` / `API_URL` |

## Run it

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
playwright install chromium

pytest              # everything
pytest -m api       # API only, no browser
pytest -m smoke     # the merge gate
pytest -m ui --headed --slowmo 300   # watch the browser
```

## Layout

```
conftest.py          fixtures: API client, test data, page objects
settings.py          environment URLs
pages/               page objects (catalog, product)
tests/api/           REST API checks
tests/ui/            critical user flows in the browser
.github/workflows/   CI: API job, then UI job
```

## Same thing in Python and TypeScript

The same 11 tests, with the same names, live in two versions: [Python + pytest](https://github.com/Ira-wte/praecova-demo) and [TypeScript + Playwright Test](https://github.com/Ira-wte/praecova-demo-ts). Pick the stack your team already writes; the practices do not change.

| Practice | Python + pytest (`praecova-demo`) | TypeScript (`praecova-demo-ts`) |
|---|---|---|
| Environments in one place | `settings.py` | `settings.ts` |
| API client | `api` fixture, `scope="session"`, `conftest.py` | `api` fixture, `scope: 'worker'`, `fixtures/apiFixtures.ts` |
| Test data from the API | `product_in_stock` fixture | `productInStock` fixture |
| Page objects, no assertions | `pages/catalog_page.py`, `pages/product_page.py` | `pages/CatalogPage.ts`, `pages/ProductPage.ts` (ESLint forbids `expect` there) |
| `data-test` locators | `selectors.set_test_id_attribute("data-test")` + `get_by_test_id()` | `testIdAttribute: 'data-test'` + `getByTestId()` |
| Layers | markers `api`, `ui` | projects `api`, `ui` + tags `@api`, `@ui` |
| Smoke set | `@pytest.mark.smoke`, `pytest -m smoke` | `{ tag: '@smoke' }`, `--grep @smoke` |
| No sleeps, no retries | `expect_response`, web-first `expect` | `waitForResponse`, web-first `expect`, `retries: 0`, ESLint `no-wait-for-timeout` |
| Traces and screenshots on failure | `--tracing retain-on-failure --screenshot only-on-failure` | `trace: 'retain-on-failure'`, `screenshot: 'only-on-failure'` |
| CI: API job, then UI job | `.github/workflows/tests.yml` | `.github/workflows/tests.yml` (+ lint, typecheck, browser cache) |

| Command | Python | TypeScript |
|---|---|---|
| Everything | `pytest` | `npx playwright test` |
| API only, no browser | `pytest -m api` | `npx playwright test --project=api` |
| Smoke | `pytest -m smoke` | `npx playwright test --grep @smoke` |
| Watch the browser | `pytest -m ui --headed --slowmo 300` | `npx playwright test --project=ui --headed` |

| Test | Python | TypeScript |
|---|---|---|
| Product list is paginated (smoke) | `test_product_list_is_paginated` | `product list is paginated` |
| Every product has the fields the shop needs | `test_every_product_has_the_fields_the_shop_needs` | `every product has the fields the shop needs` |
| Search returns only matching products ×3 | `test_search_returns_only_matching_products[pliers/hammer/saw]` | `search returns only matching products [pliers/hammer/saw]` |
| Search with no match returns empty list | `test_search_with_no_match_returns_empty_list` | `search with no match returns empty list` |
| Sort by price ascending (API) | `test_sort_by_price_ascending` | `sort by price ascending` |
| Unknown product returns 404 | `test_unknown_product_returns_404` | `unknown product returns 404` |
| Add product to cart updates the badge (smoke) | `test_add_product_to_cart_updates_the_badge` | `add product to cart updates the badge` |
| Search shows only matching products (smoke) | `test_search_shows_only_matching_products` | `search shows only matching products` |
| Sort by price low to high (UI) | `test_sort_by_price_low_to_high` | `sort by price low to high` |

The two folders sit side by side, so the links above work in a local checkout.

---

Praecova: preventive quality engineering. Every engagement starts with a paid diagnostic; this is what stage 02, Framework Setup, looks like on day one.
