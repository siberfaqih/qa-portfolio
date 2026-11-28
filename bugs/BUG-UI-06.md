# BUG-UI-06: Reset App State empties the cart but leaves the product buttons on "Remove"

| Field | Value |
|---|---|
| Severity | Low |
| Priority | P3 |
| Area | Menu: Reset App State |
| Environment | Playwright-driven Chromium, Firefox (Playwright build firefox-1572) and WebKit (Playwright webkit-2388, not Safari), macOS, https://www.saucedemo.com, user `standard_user` |
| Test case | TC-UI-33 |
| Found by | Manual case run with scripted browsers, run of 28 Nov 2026 |
| Status | Open |

## Preconditions
Logged in as standard_user; Sauce Labs Backpack and Sauce Labs Bike Light added to the cart.

## Steps to reproduce
1. Open the menu.
2. Click "Reset App State".
3. Look at the cart badge and the buttons on the Products page (wait a few seconds).

## Expected result
The cart badge disappears and every button reads "Add to cart".

## Actual result
The badge disappears, but the Backpack and Bike Light buttons still read "Remove" (checked again after 2.5 s: unchanged). Reloading the page shows the correct "Add to cart" buttons.

## Evidence
- `evidence/BUG-UI-06_TC-UI-33_reset-app-state_chromium.png`
- `evidence/BUG-UI-06_TC-UI-33_reset-app-state_firefox.png`
- `evidence/BUG-UI-06_TC-UI-33_reset-app-state_webkit.png`

## Notes
Same result in all three engines. The button labels are stale until the page is reloaded. I did not test what clicking a stale "Remove" button does.
