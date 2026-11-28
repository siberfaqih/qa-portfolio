# BUG-UI-08: Focused controls have no visible focus indicator

| Field | Value |
|---|---|
| Severity | Medium |
| Priority | P3 |
| Area | Whole site: focus styling |
| Environment | Playwright-driven Chromium, Firefox (Playwright build firefox-1572) and WebKit (Playwright webkit-2388, not Safari), macOS, https://www.saucedemo.com, user `standard_user` |
| Test case | TC-UI-32 |
| Found by | Manual case run with scripted browsers, run of 28 Nov 2026 |
| Status | Open |

## Preconditions
Sauce Demo, logged out.

## Steps to reproduce
1. Press Tab to move through the login form, the Products page, the cart and the checkout steps.
2. Look at the focused control each time.

## Expected result
Each focused control is clearly marked (outline, border or colour change).

## Actual result
For every control checked (username, password, Login, Add to cart, Checkout, the three checkout fields, Continue, Finish) the focused control looked the same as the unfocused one: `outline` is `none` and no border, shadow or colour changes. A keyboard user cannot see where they are.

## Evidence
- `evidence/BUG-UI-08_TC-UI-32_focus-login-button_chromium.png`
- `evidence/BUG-UI-08_TC-UI-32_focus-checkout_chromium.png`
- `evidence/BUG-UI-08_TC-UI-32_focus-checkout_firefox.png`
- `evidence/BUG-UI-08_TC-UI-32_focus-checkout_webkit.png`

## Notes
Relates to WCAG 2.4.7 Focus Visible (Level AA). The check compared the focused element's computed style with an unfocused copy, then confirmed by eye on screenshots. It covers only the controls listed.
