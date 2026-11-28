# BUG-UI-05: Clicking a product opens a different product's detail page

| Field | Value |
|---|---|
| Severity | High |
| Priority | P2 |
| Area | Inventory: product detail |
| Environment | Chromium (Playwright, Desktop Chrome profile), https://www.saucedemo.com, user `problem_user` |
| Test case | TC-UI-15 |
| Found by | Playwright, run of 28 Nov 2026 |
| Status | Open |

## Preconditions
Logged in as problem_user, on Products.

## Steps to reproduce
1. Click the product name "Sauce Labs Backpack".

## Expected result
The detail page for Sauce Labs Backpack opens.

## Actual result
The detail page for "Sauce Labs Fleece Jacket" opens instead. A shopper who adds to cart from this page buys the wrong item.

## Evidence
- `evidence/BUG-UI-05_TC-UI-15_wrong-product.png`
- `evidence/BUG-UI-05_TC-UI-15_wrong-product.webm`

## Notes
The first run reported this test as passed because it read the product list before it had loaded; the test was fixed to wait for all 6 products, and the defect then showed.
