# BUG-UI-03: All product images show the same broken placeholder image

| Field | Value |
|---|---|
| Severity | Medium |
| Priority | P2 |
| Area | Inventory: product images |
| Environment | Chromium (Playwright, Desktop Chrome profile), https://www.saucedemo.com, user `problem_user` |
| Test case | TC-UI-11 |
| Found by | Playwright, run of 28 Nov 2026 |
| Status | Open |

## Preconditions
Logged in as problem_user, on Products.

## Steps to reproduce
1. Look at the image of each of the 6 products (or inspect each image's `src`).

## Expected result
Each product shows its own photo.

## Actual result
All 6 images use the same file, `/assets/sl-404-Cq1a9k9X.jpg` (a dog photo), so shoppers cannot see what they are buying.

## Evidence
- `evidence/BUG-UI-03_TC-UI-11_images.png`

## Notes
Always reproducible. Name and price are still correct.
