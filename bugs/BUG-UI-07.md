# BUG-UI-07: Cart link cannot be reached with the keyboard, so keyboard users cannot open the cart

| Field | Value |
|---|---|
| Severity | High |
| Priority | P2 |
| Area | Header: cart link (Products page) |
| Environment | Playwright-driven Chromium, Firefox (Playwright build firefox-1572) and WebKit (Playwright webkit-2388, not Safari), macOS, https://www.saucedemo.com, user `standard_user` |
| Test case | TC-UI-32 |
| Found by | Manual case run with scripted browsers, run of 28 Nov 2026 |
| Status | Open |

## Preconditions
Logged in as standard_user, on Products.

## Steps to reproduce
1. Press Tab repeatedly from the top of the page and note each focused control (Shift+Tab also tried from the first "Add to cart" button).
2. Look for the cart link.

## Expected result
The cart link receives focus and Enter opens the cart.

## Actual result
The focus order is: menu button, sort dropdown, product links and buttons, then the three social links. The cart link is never focused. In the page source it is `<a class="shopping_cart_link" role="button">` with no `href`, so it is not part of the Tab order. A keyboard-only user can add items but cannot open the cart. Login, adding to cart and the whole checkout (from the cart page on) worked with the keyboard when the cart page was opened by URL.

## Evidence
- `evidence/BUG-UI-07_TC-UI-32_tab-order_chromium.txt`
- `evidence/BUG-UI-07_TC-UI-32_tab-order_firefox.txt`
- `evidence/BUG-UI-07_TC-UI-32_tab-order_webkit.txt`

## Notes
Same in all three engines. Relates to WCAG 2.1.1 Keyboard (Level A). WebKit was driven with Option+Tab because Safari skips buttons and links on a plain Tab by default.
