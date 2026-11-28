"""Writes one Markdown bug report per defect found in the 28 Nov 2026 run (run: python3 bugs/build_bugs.py)."""
from pathlib import Path

HERE = Path(__file__).parent
WEB_ENV = "Chromium (Playwright, Desktop Chrome profile), https://www.saucedemo.com, user `problem_user`"
MANUAL_ENV = "Playwright-driven Chromium, Firefox (Playwright build firefox-1572) and WebKit (Playwright webkit-2388, not Safari), macOS, https://www.saucedemo.com, user `standard_user`"
API_ENV = "Newman (Postman runtime 7.39), https://restful-booker.herokuapp.com"
BOOKING = '''{
  "firstname": "QA<run-tag>", "lastname": "Tester", "totalprice": 150, "depositpaid": true,
  "bookingdates": { "checkin": "2027-01-10", "checkout": "2027-01-12" }, "additionalneeds": "Breakfast"
}'''

bugs = [
    dict(id="BUG-UI-01", title="Typing in Last Name overwrites First Name, so checkout can never be completed",
         sev="Critical", pri="P1", area="Checkout: Your Information", env=WEB_ENV,
         tc="TC-UI-27 (root cause); also fails TC-UI-23, TC-UI-24, TC-UI-26", by="Playwright",
         pre="Logged in as problem_user; Backpack and Bike Light in the cart; on Checkout: Your Information.",
         steps=["Type `Rina` in First Name.", "Type `Putri` in Last Name, one key at a time.", "Look at both fields, then fill Postal Code and click Continue."],
         expected="First Name shows `Rina`, Last Name shows `Putri`, and Continue opens Checkout: Overview.",
         actual="Each key typed in Last Name replaces the whole First Name value: First Name ends as `i` (the last letter typed) and Last Name stays empty. Continue shows \"Error: Last Name is required\", even when every field was filled. Because the same error appears whatever the user leaves empty, the First Name and Postal Code validation messages are never reached (TC-UI-24, TC-UI-26).",
         evidence=["`evidence/BUG-UI-01_TC-UI-27_last-name-field.png`: First Name = `i`, Last Name empty",
                   "`evidence/BUG-UI-01_TC-UI-27_last-name-field.webm`: video of the typing",
                   "`evidence/BUG-UI-01_TC-UI-23_checkout-blocked.png`: still on step one after Continue"],
         notes="Always reproducible. No workaround in the UI: no order can be placed. Probably the Last Name input's change handler writes into the First Name state."),
    dict(id="BUG-UI-02", title="Product sorting has no effect (name and price options)",
         sev="Medium", pri="P2", area="Inventory: sort dropdown", env=WEB_ENV,
         tc="TC-UI-12, TC-UI-13, TC-UI-14", by="Playwright",
         pre="Logged in as problem_user, on Products.",
         steps=["Choose \"Name (Z to A)\" in the sort dropdown.", "Repeat with \"Price (low to high)\" and \"Price (high to low)\"."],
         expected="The list is re-ordered for each option.",
         actual="The list stays in the default A-to-Z order for every option, and the dropdown keeps showing \"Name (A to Z)\". Price low-to-high returned 29.99, 9.99, 15.99, 49.99, 7.99, 15.99.",
         evidence=["`evidence/BUG-UI-02_TC-UI-12_sort-name.png`", "`evidence/BUG-UI-02_TC-UI-13_sort-price.png`"],
         notes="Always reproducible. Users can still browse all 6 products, so the impact is limited."),
    dict(id="BUG-UI-03", title="All product images show the same broken placeholder image",
         sev="Medium", pri="P2", area="Inventory: product images", env=WEB_ENV,
         tc="TC-UI-11", by="Playwright",
         pre="Logged in as problem_user, on Products.",
         steps=["Look at the image of each of the 6 products (or inspect each image's `src`)."],
         expected="Each product shows its own photo.",
         actual="All 6 images use the same file, `/assets/sl-404-Cq1a9k9X.jpg` (a dog photo), so shoppers cannot see what they are buying.",
         evidence=["`evidence/BUG-UI-03_TC-UI-11_images.png`"],
         notes="Always reproducible. Name and price are still correct."),
    dict(id="BUG-UI-04", title="Half of the \"Add to cart\" buttons do nothing",
         sev="High", pri="P1", area="Inventory: Add to cart", env=WEB_ENV,
         tc="TC-UI-20", by="Playwright",
         pre="Logged in as problem_user, on Products, cart empty.",
         steps=["Click \"Add to cart\" on each of the 6 products.", "Check the cart badge and the buttons."],
         expected="Cart badge shows 6 and every button changes to \"Remove\".",
         actual="Cart badge shows 3. The buttons for Sauce Labs Bolt T-Shirt, Sauce Labs Fleece Jacket and Test.allTheThings() T-Shirt (Red) still read \"Add to cart\" after being clicked, so those products cannot be bought.",
         evidence=["`evidence/BUG-UI-04_TC-UI-20_add-to-cart.png`", "`evidence/BUG-UI-04_TC-UI-20_add-to-cart.webm`"],
         notes="Reproduced in both runs on 28 Nov 2026."),
    dict(id="BUG-UI-05", title="Clicking a product opens a different product's detail page",
         sev="High", pri="P2", area="Inventory: product detail", env=WEB_ENV,
         tc="TC-UI-15", by="Playwright",
         pre="Logged in as problem_user, on Products.",
         steps=["Click the product name \"Sauce Labs Backpack\"."],
         expected="The detail page for Sauce Labs Backpack opens.",
         actual="The detail page for \"Sauce Labs Fleece Jacket\" opens instead. A shopper who adds to cart from this page buys the wrong item.",
         evidence=["`evidence/BUG-UI-05_TC-UI-15_wrong-product.png`", "`evidence/BUG-UI-05_TC-UI-15_wrong-product.webm`"],
         notes="The first run reported this test as passed because it read the product list before it had loaded; the test was fixed to wait for all 6 products, and the defect then showed."),
    dict(id="BUG-UI-06", title="Reset App State empties the cart but leaves the product buttons on \"Remove\"",
         sev="Low", pri="P3", area="Menu: Reset App State", env=MANUAL_ENV,
         tc="TC-UI-33", by="Manual case run with scripted browsers",
         pre="Logged in as standard_user; Sauce Labs Backpack and Sauce Labs Bike Light added to the cart.",
         steps=["Open the menu.", "Click \"Reset App State\".", "Look at the cart badge and the buttons on the Products page (wait a few seconds)."],
         expected="The cart badge disappears and every button reads \"Add to cart\".",
         actual="The badge disappears, but the Backpack and Bike Light buttons still read \"Remove\" (checked again after 2.5 s: unchanged). Reloading the page shows the correct \"Add to cart\" buttons.",
         evidence=["`evidence/BUG-UI-06_TC-UI-33_reset-app-state_chromium.png`", "`evidence/BUG-UI-06_TC-UI-33_reset-app-state_firefox.png`", "`evidence/BUG-UI-06_TC-UI-33_reset-app-state_webkit.png`"],
         notes="Same result in all three engines. The button labels are stale until the page is reloaded. I did not test what clicking a stale \"Remove\" button does."),
    dict(id="BUG-UI-07", title="Cart link cannot be reached with the keyboard, so keyboard users cannot open the cart",
         sev="High", pri="P2", area="Header: cart link (Products page)", env=MANUAL_ENV,
         tc="TC-UI-32", by="Manual case run with scripted browsers",
         pre="Logged in as standard_user, on Products.",
         steps=["Press Tab repeatedly from the top of the page and note each focused control (Shift+Tab also tried from the first \"Add to cart\" button).", "Look for the cart link."],
         expected="The cart link receives focus and Enter opens the cart.",
         actual="The focus order is: menu button, sort dropdown, product links and buttons, then the three social links. The cart link is never focused. In the page source it is `<a class=\"shopping_cart_link\" role=\"button\">` with no `href`, so it is not part of the Tab order. A keyboard-only user can add items but cannot open the cart. Login, adding to cart and the whole checkout (from the cart page on) worked with the keyboard when the cart page was opened by URL.",
         evidence=["`evidence/BUG-UI-07_TC-UI-32_tab-order_chromium.txt`", "`evidence/BUG-UI-07_TC-UI-32_tab-order_firefox.txt`", "`evidence/BUG-UI-07_TC-UI-32_tab-order_webkit.txt`"],
         notes="Same in all three engines. Relates to WCAG 2.1.1 Keyboard (Level A). WebKit was driven with Option+Tab because Safari skips buttons and links on a plain Tab by default."),
    dict(id="BUG-UI-08", title="Focused controls have no visible focus indicator",
         sev="Medium", pri="P3", area="Whole site: focus styling", env=MANUAL_ENV,
         tc="TC-UI-32", by="Manual case run with scripted browsers",
         pre="Sauce Demo, logged out.",
         steps=["Press Tab to move through the login form, the Products page, the cart and the checkout steps.", "Look at the focused control each time."],
         expected="Each focused control is clearly marked (outline, border or colour change).",
         actual="For every control checked (username, password, Login, Add to cart, Checkout, the three checkout fields, Continue, Finish) the focused control looked the same as the unfocused one: `outline` is `none` and no border, shadow or colour changes. A keyboard user cannot see where they are.",
         evidence=["`evidence/BUG-UI-08_TC-UI-32_focus-login-button_chromium.png`", "`evidence/BUG-UI-08_TC-UI-32_focus-checkout_chromium.png`", "`evidence/BUG-UI-08_TC-UI-32_focus-checkout_firefox.png`", "`evidence/BUG-UI-08_TC-UI-32_focus-checkout_webkit.png`"],
         notes="Relates to WCAG 2.4.7 Focus Visible (Level AA). The check compared the focused element's computed style with an unfocused copy, then confirmed by eye on screenshots. It covers only the controls listed."),
    dict(id="BUG-API-01", title="Creating a booking without `firstname` returns 500 Internal Server Error",
         sev="High", pri="P1", area="POST /booking", env=API_ENV, tc="API-12", by="Newman",
         pre="None.",
         steps=["POST /booking with the standard body but without the `firstname` field."],
         expected="400 Bad Request with a message naming the missing field.",
         actual="`500 Internal Server Error`, body `Internal Server Error`. Missing input crashes the request instead of being validated.",
         evidence=["`evidence/api-run-2026-11-28.html`, request API-12"],
         notes="Server errors on user input also hide real outages in monitoring."),
    dict(id="BUG-API-02", title="Booking with checkout before checkin is accepted",
         sev="High", pri="P2", area="POST /booking", env=API_ENV, tc="API-13", by="Newman",
         pre="None.",
         steps=["POST /booking with `checkin` 2027-02-10 and `checkout` 2027-02-01."],
         expected="400 Bad Request; no booking created.",
         actual="`200 OK`; booking 1397 is created with checkout nine days before checkin.",
         evidence=["`evidence/api-run-2026-11-28.html`, request API-13"],
         notes="Impossible stays reach reports and billing."),
    dict(id="BUG-API-03", title="Booking with a negative total price is accepted",
         sev="Medium", pri="P2", area="POST /booking", env=API_ENV, tc="API-14", by="Newman",
         pre="None.",
         steps=["POST /booking with `totalprice: -50`."],
         expected="400 Bad Request; no booking created.",
         actual="`200 OK`; booking 1400 is stored with `totalprice: -50`.",
         evidence=["`evidence/api-run-2026-11-28.html`, request API-14"],
         notes=""),
    dict(id="BUG-API-04", title="Invalid dates are stored as \"0NaN-aN-aN\" instead of being rejected",
         sev="Medium", pri="P2", area="POST /booking", env=API_ENV, tc="API-15", by="Newman",
         pre="None.",
         steps=["POST /booking with `checkin: 2027-13-45` and `checkout: 2027-14-50`."],
         expected="400 Bad Request; no booking created.",
         actual="`200 OK`; booking 1404 is stored with both dates as `0NaN-aN-aN`, which breaks any client that reads them.",
         evidence=["`evidence/api-run-2026-11-28.html`, request API-15"],
         notes=""),
    dict(id="BUG-API-05", title="Non-numeric price is silently saved as null",
         sev="Medium", pri="P2", area="POST /booking", env=API_ENV, tc="API-16", by="Newman",
         pre="None.",
         steps=["POST /booking with `totalprice: \"one hundred\"`."],
         expected="400 Bad Request; no booking created.",
         actual="`200 OK`; booking 1407 is stored with `totalprice: null`. The caller gets no sign that the price was lost.",
         evidence=["`evidence/api-run-2026-11-28.html`, request API-16"],
         notes=""),
    dict(id="BUG-API-06", title="Wrong password on /auth returns 200 OK instead of 401",
         sev="Low", pri="P3", area="POST /auth", env=API_ENV, tc="API-03", by="Newman",
         pre="None.",
         steps=["POST /auth with `username: admin`, `password: wrong-password`."],
         expected="401 Unauthorized (no token).",
         actual="`200 OK` with body `{\"reason\":\"Bad credentials\"}`. No token is issued (correct), but clients that check the status code treat the failed login as a success.",
         evidence=["`evidence/api-run-2026-11-28.html`, request API-03"],
         notes=""),
    dict(id="BUG-API-07", title="DELETE /booking/{id} returns 201 Created",
         sev="Low", pri="P3", area="DELETE /booking/{id}", env=API_ENV, tc="API-10", by="Newman",
         pre="Valid token; an existing booking.",
         steps=["DELETE /booking/{id} with the token cookie.", "GET the same booking."],
         expected="200 OK or 204 No Content; booking gone.",
         actual="`201 Created`. The booking is deleted (GET returns 404, API-11 passes), but 201 means \"resource created\", which is misleading for clients.",
         evidence=["`evidence/api-run-2026-11-28.html`, requests API-10 and API-11"],
         notes="Behaviour correct, status code wrong."),
]

for b in bugs:
    steps = "\n".join(f"{i}. {s}" for i, s in enumerate(b["steps"], 1))
    ev = "\n".join(f"- {e}" for e in b["evidence"])
    body = f"""# {b['id']}: {b['title']}

| Field | Value |
|---|---|
| Severity | {b['sev']} |
| Priority | {b['pri']} |
| Area | {b['area']} |
| Environment | {b['env']} |
| Test case | {b['tc']} |
| Found by | {b['by']}, run of 28 Nov 2026 |
| Status | Open |

## Preconditions
{b['pre']}

## Steps to reproduce
{steps}

## Expected result
{b['expected']}

## Actual result
{b['actual']}

## Evidence
{ev}
""" + (f"\n## Notes\n{b['notes']}\n" if b["notes"] else "")
    (HERE / f"{b['id']}.md").write_text(body)

index = ["# Bugs found", "", "Run of 28 Nov 2026. Each report follows `docs/bug-report-template.md`.", "",
         "| ID | Summary | Severity | Test case |", "|---|---|---|---|"]
index += [f"| [{b['id']}]({b['id']}.md) | {b['title']} | {b['sev']} | {b['tc'].split(' (')[0].split(';')[0]} |" for b in bugs]
(HERE / "README.md").write_text("\n".join(index) + "\n")
print(len(bugs), "bug reports")
