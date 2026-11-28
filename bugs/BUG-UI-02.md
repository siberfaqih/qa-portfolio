# BUG-UI-02: Product sorting has no effect (name and price options)

| Field | Value |
|---|---|
| Severity | Medium |
| Priority | P2 |
| Area | Inventory: sort dropdown |
| Environment | Chromium (Playwright, Desktop Chrome profile), https://www.saucedemo.com, user `problem_user` |
| Test case | TC-UI-12, TC-UI-13, TC-UI-14 |
| Found by | Playwright, run of 28 Nov 2026 |
| Status | Open |

## Preconditions
Logged in as problem_user, on Products.

## Steps to reproduce
1. Choose "Name (Z to A)" in the sort dropdown.
2. Repeat with "Price (low to high)" and "Price (high to low)".

## Expected result
The list is re-ordered for each option.

## Actual result
The list stays in the default A-to-Z order for every option, and the dropdown keeps showing "Name (A to Z)". Price low-to-high returned 29.99, 9.99, 15.99, 49.99, 7.99, 15.99.

## Evidence
- `evidence/BUG-UI-02_TC-UI-12_sort-name.png`
- `evidence/BUG-UI-02_TC-UI-13_sort-price.png`

## Notes
Always reproducible. Users can still browse all 6 products, so the impact is limited.
