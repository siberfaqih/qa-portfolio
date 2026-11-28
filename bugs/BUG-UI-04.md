# BUG-UI-04: Half of the "Add to cart" buttons do nothing

| Field | Value |
|---|---|
| Severity | High |
| Priority | P1 |
| Area | Inventory: Add to cart |
| Environment | Chromium (Playwright, Desktop Chrome profile), https://www.saucedemo.com, user `problem_user` |
| Test case | TC-UI-20 |
| Found by | Playwright, run of 28 Nov 2026 |
| Status | Open |

## Preconditions
Logged in as problem_user, on Products, cart empty.

## Steps to reproduce
1. Click "Add to cart" on each of the 6 products.
2. Check the cart badge and the buttons.

## Expected result
Cart badge shows 6 and every button changes to "Remove".

## Actual result
Cart badge shows 3. The buttons for Sauce Labs Bolt T-Shirt, Sauce Labs Fleece Jacket and Test.allTheThings() T-Shirt (Red) still read "Add to cart" after being clicked, so those products cannot be bought.

## Evidence
- `evidence/BUG-UI-04_TC-UI-20_add-to-cart.png`
- `evidence/BUG-UI-04_TC-UI-20_add-to-cart.webm`

## Notes
Reproduced in both runs on 28 Nov 2026.
