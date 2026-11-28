# BUG-UI-01: Typing in Last Name overwrites First Name, so checkout can never be completed

| Field | Value |
|---|---|
| Severity | Critical |
| Priority | P1 |
| Area | Checkout: Your Information |
| Environment | Chromium (Playwright, Desktop Chrome profile), https://www.saucedemo.com, user `problem_user` |
| Test case | TC-UI-27 (root cause); also fails TC-UI-23, TC-UI-24, TC-UI-26 |
| Found by | Playwright, run of 28 Nov 2026 |
| Status | Open |

## Preconditions
Logged in as problem_user; Backpack and Bike Light in the cart; on Checkout: Your Information.

## Steps to reproduce
1. Type `Rina` in First Name.
2. Type `Putri` in Last Name, one key at a time.
3. Look at both fields, then fill Postal Code and click Continue.

## Expected result
First Name shows `Rina`, Last Name shows `Putri`, and Continue opens Checkout: Overview.

## Actual result
Each key typed in Last Name replaces the whole First Name value: First Name ends as `i` (the last letter typed) and Last Name stays empty. Continue shows "Error: Last Name is required", even when every field was filled. Because the same error appears whatever the user leaves empty, the First Name and Postal Code validation messages are never reached (TC-UI-24, TC-UI-26).

## Evidence
- `evidence/BUG-UI-01_TC-UI-27_last-name-field.png`: First Name = `i`, Last Name empty
- `evidence/BUG-UI-01_TC-UI-27_last-name-field.webm`: video of the typing
- `evidence/BUG-UI-01_TC-UI-23_checkout-blocked.png`: still on step one after Continue

## Notes
Always reproducible. No workaround in the UI: no order can be placed. Probably the Last Name input's change handler writes into the First Name state.
