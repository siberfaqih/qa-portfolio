# Bugs found

Run of 28 Nov 2026. Each report follows `docs/bug-report-template.md`.

| ID | Summary | Severity | Test case |
|---|---|---|---|
| [BUG-UI-01](BUG-UI-01.md) | Typing in Last Name overwrites First Name, so checkout can never be completed | Critical | TC-UI-27 |
| [BUG-UI-02](BUG-UI-02.md) | Product sorting has no effect (name and price options) | Medium | TC-UI-12, TC-UI-13, TC-UI-14 |
| [BUG-UI-03](BUG-UI-03.md) | All product images show the same broken placeholder image | Medium | TC-UI-11 |
| [BUG-UI-04](BUG-UI-04.md) | Half of the "Add to cart" buttons do nothing | High | TC-UI-20 |
| [BUG-UI-05](BUG-UI-05.md) | Clicking a product opens a different product's detail page | High | TC-UI-15 |
| [BUG-UI-06](BUG-UI-06.md) | Reset App State empties the cart but leaves the product buttons on "Remove" | Low | TC-UI-33 |
| [BUG-UI-07](BUG-UI-07.md) | Cart link cannot be reached with the keyboard, so keyboard users cannot open the cart | High | TC-UI-32 |
| [BUG-UI-08](BUG-UI-08.md) | Focused controls have no visible focus indicator | Medium | TC-UI-32 |
| [BUG-API-01](BUG-API-01.md) | Creating a booking without `firstname` returns 500 Internal Server Error | High | API-12 |
| [BUG-API-02](BUG-API-02.md) | Booking with checkout before checkin is accepted | High | API-13 |
| [BUG-API-03](BUG-API-03.md) | Booking with a negative total price is accepted | Medium | API-14 |
| [BUG-API-04](BUG-API-04.md) | Invalid dates are stored as "0NaN-aN-aN" instead of being rejected | Medium | API-15 |
| [BUG-API-05](BUG-API-05.md) | Non-numeric price is silently saved as null | Medium | API-16 |
| [BUG-API-06](BUG-API-06.md) | Wrong password on /auth returns 200 OK instead of 401 | Low | API-03 |
| [BUG-API-07](BUG-API-07.md) | DELETE /booking/{id} returns 201 Created | Low | API-10 |
