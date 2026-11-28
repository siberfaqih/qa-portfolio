"""Writes docs/test-cases.csv (run: python3 docs/build_test_cases.py)."""
import csv
from pathlib import Path

COLS = ["ID", "Module", "Title", "Preconditions", "Steps", "Test data", "Expected result",
        "Priority", "Type", "Automated in", "Status", "Actual result", "Bug ID"]

SD = "Sauce Demo, logged out"
LI = "Logged in"
CO = "Logged in; Backpack + Bike Light in cart; on Checkout: Your Information"

rows = [
    # ---- UI: login
    ("TC-UI-01", "Login", "Valid credentials open the Products page", SD,
     "1. Enter username and password\n2. Click Login", "standard_user / secret_sauce",
     "Products page opens (URL /inventory.html, title 'Products')", "High", "Functional", "login.spec.ts"),
    ("TC-UI-02", "Login", "Locked-out user cannot log in", SD,
     "1. Enter locked_out_user + valid password\n2. Click Login", "locked_out_user / secret_sauce",
     "Error: user has been locked out; stays on login page", "High", "Negative", "login.spec.ts"),
    ("TC-UI-03", "Login", "Wrong password is rejected", SD,
     "1. Enter valid username, wrong password\n2. Click Login", "standard_user / wrong_password",
     "Error: username and password do not match", "High", "Negative", "login.spec.ts"),
    ("TC-UI-04", "Login", "Username is required", SD, "1. Leave username empty\n2. Enter password\n3. Click Login",
     "(empty) / secret_sauce", "Error: Username is required", "Medium", "Validation", "login.spec.ts"),
    ("TC-UI-05", "Login", "Password is required", SD, "1. Enter username\n2. Leave password empty\n3. Click Login",
     "standard_user / (empty)", "Error: Password is required", "Medium", "Validation", "login.spec.ts"),
    ("TC-UI-06", "Login", "Inventory cannot be opened without login", SD, "1. Open /inventory.html directly", "-",
     "Redirected to login with 'only access ... when you are logged in' error", "High", "Security/Access", "login.spec.ts"),
    ("TC-UI-07", "Login", "Logout ends the session", LI, "1. Open menu\n2. Click Logout\n3. Open /inventory.html",
     "standard_user", "Login page shown; inventory not reachable after logout", "High", "Functional", "login.spec.ts"),
    # ---- UI: inventory
    ("TC-UI-10", "Inventory", "6 products listed with name, price, image", LI, "1. View Products page", "-",
     "6 products, each with name, $ price and visible image", "High", "Functional", "inventory.spec.ts"),
    ("TC-UI-11", "Inventory", "Each product shows its own image", LI, "1. Compare product images", "-",
     "6 different images, each matching its product", "Medium", "UI", "inventory.spec.ts"),
    ("TC-UI-12", "Inventory", "Sort by name Z to A", LI, "1. Choose 'Name (Z to A)'", "-",
     "Products in descending alphabetical order", "Medium", "Functional", "inventory.spec.ts"),
    ("TC-UI-13", "Inventory", "Sort by price low to high", LI, "1. Choose 'Price (low to high)'", "-",
     "Prices in ascending order", "Medium", "Functional", "inventory.spec.ts"),
    ("TC-UI-14", "Inventory", "Sort by price high to low", LI, "1. Choose 'Price (high to low)'", "-",
     "Prices in descending order", "Medium", "Functional", "inventory.spec.ts"),
    ("TC-UI-15", "Inventory", "Product detail matches the clicked product", LI,
     "1. Click each product name\n2. Check detail page\n3. Back to products", "All 6 products",
     "Detail page shows the same product that was clicked", "High", "Functional", "inventory.spec.ts"),
    # ---- UI: cart
    ("TC-UI-20", "Cart", "Add all products updates badge", LI, "1. Click 'Add to cart' on all 6 products", "-",
     "Cart badge shows 6; every button changes to 'Remove'", "High", "Functional", "cart-checkout.spec.ts"),
    ("TC-UI-21", "Cart", "Remove item from cart", LI, "1. Add Backpack\n2. Open cart\n3. Click Remove", "-",
     "Cart empty; badge disappears", "High", "Functional", "cart-checkout.spec.ts"),
    ("TC-UI-22", "Cart", "Cart kept after Continue Shopping", LI, "1. Add Bike Light\n2. Open cart\n3. Continue Shopping", "-",
     "Back on Products; badge still shows 1", "Medium", "Functional", "cart-checkout.spec.ts"),
    # ---- UI: checkout
    ("TC-UI-23", "Checkout", "Complete order with correct totals", CO,
     "1. Fill first name, last name, postal code\n2. Continue\n3. Check totals\n4. Finish",
     "Rina / Putri / 17113", "Item total = sum of prices; Total = item total + tax; 'Thank you for your order!'; cart emptied",
     "High", "E2E", "cart-checkout.spec.ts"),
    ("TC-UI-24", "Checkout", "First name is required", CO, "1. Leave first name empty\n2. Continue", "- / Putri / 17113",
     "Error: First Name is required", "Medium", "Validation", "cart-checkout.spec.ts"),
    ("TC-UI-25", "Checkout", "Last name is required", CO, "1. Leave last name empty\n2. Continue", "Rina / - / 17113",
     "Error: Last Name is required", "Medium", "Validation", "cart-checkout.spec.ts"),
    ("TC-UI-26", "Checkout", "Postal code is required", CO, "1. Leave postal code empty\n2. Continue", "Rina / Putri / -",
     "Error: Postal Code is required", "Medium", "Validation", "cart-checkout.spec.ts"),
    ("TC-UI-27", "Checkout", "Last name field keeps typed text", CO, "1. Type first name\n2. Type last name", "Rina / Putri",
     "Each field shows exactly what was typed", "High", "Functional", "cart-checkout.spec.ts"),
    # ---- UI: manual-only
    ("TC-UI-30", "Layout", "Mobile layout is usable", "Phone or DevTools 375px wide",
     "1. Log in\n2. Browse, add to cart, checkout", "standard_user",
     "No horizontal scrolling; buttons tappable; text readable", "Medium", "Responsive", "standard_user-mobile (partly)"),
    ("TC-UI-31", "Layout", "Cross-browser check", "Chrome, Firefox, Safari",
     "1. Run TC-UI-01, 10, 20, 23 in each browser", "standard_user", "Same behaviour and layout in all browsers",
     "Medium", "Compatibility", "Manual"),
    ("TC-UI-32", "Accessibility", "Login and checkout work with keyboard only", SD,
     "1. Use Tab/Enter only to log in, add item, checkout", "standard_user",
     "All controls reachable and usable; focus visible", "Low", "Accessibility", "Manual"),
    ("TC-UI-33", "Menu", "Reset App State clears the cart", "Logged in; 2 items in cart",
     "1. Open menu\n2. Click Reset App State", "-", "Cart badge removed; buttons back to 'Add to cart'",
     "Low", "Functional", "Manual"),
]

api = [
    ("API-01", "Health", "Health check responds", "-", "GET /ping", "-", "201 within 2 s", "Low", "Smoke"),
    ("API-02", "Auth", "Token issued for valid credentials", "-", "POST /auth", "admin / password123",
     "200 with non-empty token", "High", "Functional"),
    ("API-03", "Auth", "Wrong password is rejected", "-", "POST /auth", "admin / wrong-password",
     "401; no token", "High", "Negative"),
    ("API-04", "Booking", "Create booking", "-", "POST /booking", "valid booking JSON",
     "200; numeric bookingid; stored data equals request", "High", "Functional"),
    ("API-05", "Booking", "Get booking by id", "API-04 done", "GET /booking/{id}", "-",
     "200; fields and types match schema", "High", "Contract"),
    ("API-06", "Booking", "Filter bookings by name", "API-04 done", "GET /booking?firstname=&lastname=", "run tag",
     "200; list contains the new id", "Medium", "Functional"),
    ("API-07", "Booking", "Full update with token", "Token from API-02", "PUT /booking/{id}", "new price, needs, checkout",
     "200; all fields updated", "High", "Functional"),
    ("API-08", "Booking", "Partial update with token", "Token from API-02", "PATCH /booking/{id}", "lastname only",
     "200; only lastname changes", "Medium", "Functional"),
    ("API-09", "Booking", "Update without token is refused", "-", "PUT /booking/{id} without cookie", "-",
     "403", "High", "Security/Access"),
    ("API-10", "Booking", "Delete with token", "Token from API-02", "DELETE /booking/{id}", "-",
     "200 or 204", "High", "Functional"),
    ("API-11", "Booking", "Deleted booking is gone", "API-10 done", "GET /booking/{id}", "-", "404", "High", "Functional"),
    ("API-12", "Validation", "Missing firstname is rejected", "-", "POST /booking", "no firstname",
     "400; no booking; never 5xx", "High", "Negative"),
    ("API-13", "Validation", "Checkout before checkin is rejected", "-", "POST /booking", "checkout < checkin",
     "400; no booking", "High", "Negative"),
    ("API-14", "Validation", "Negative price is rejected", "-", "POST /booking", "totalprice -50",
     "400; no booking", "Medium", "Negative"),
    ("API-15", "Validation", "Impossible date is rejected", "-", "POST /booking", "2027-13-45",
     "400; no booking", "Medium", "Negative"),
    ("API-16", "Validation", "Price as text is rejected", "-", "POST /booking", "\"one hundred\"",
     "400; no booking", "Medium", "Negative"),
    ("API-17", "Validation", "Non-numeric id handled", "-", "GET /booking/abc", "-", "404 or 400, never 5xx",
     "Low", "Negative"),
]

out = Path(__file__).parent / "test-cases.csv"
with out.open("w", newline="") as f:
    w = csv.writer(f)
    w.writerow(COLS)
    for r in rows:
        w.writerow(list(r) + ["Not run", "", ""])
    for r in api:
        w.writerow(list(r) + ["restful-booker.postman_collection.json", "Not run", "", ""])
print(len(rows) + len(api), "test cases")
