# Manual cases TC-UI-31 to 33: run of 28 Nov 2026

User: `standard_user` on https://www.saucedemo.com. Run with `node docs/manual-run-2026-11-28/run.mjs <output-dir>` (Playwright 1.65.1 drives the browsers; clicks and key presses are scripted).

| Case | Result | Bugs |
|---|---|---|
| TC-UI-31 Cross-browser check | Pass (partial): same behaviour and layout in Chromium, Firefox and WebKit | |
| TC-UI-32 Keyboard only | Fail: cart link not reachable, no visible focus | [BUG-UI-07](../../bugs/BUG-UI-07.md), [BUG-UI-08](../../bugs/BUG-UI-08.md) |
| TC-UI-33 Reset App State | Fail: buttons stay on "Remove" until reload | [BUG-UI-06](../../bugs/BUG-UI-06.md) |

## Limits
- The browsers are Playwright's builds of Chromium, Firefox and WebKit. **Real Safari and real Chrome were not tested**; WebKit is a stand-in for Safari.
- A person did not press the keys: the keyboard steps are scripted key events. WebKit was driven with Option+Tab because Safari skips buttons and links on a plain Tab.
- Focus visibility was judged by comparing the focused element's computed style with an unfocused copy, then checked by eye on screenshots.

## Files
- `results.json`: every step with pass/fail and detail.
- `TC-UI-31_*`: Products page and checkout overview per browser.
- `TC-UI-32_*_focus.txt`, `TC-UI-32_*_tab-order-inventory.txt`: focus notes and Tab order per browser.
