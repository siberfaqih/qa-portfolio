# Test Plan: Sauce Demo (web) and Restful-Booker (API)

**Author:** Muhammad Faqih  
**Version:** 1.0

## 1. Purpose
Check that the main shopping flow of the Sauce Demo web store and the booking API of Restful-Booker work as expected, find defects, and report them so a developer can reproduce and fix them.

Both systems are public practice applications built for testers. No production system or real customer data is involved.

## 2. Scope

| In scope | Out of scope |
|---|---|
| **Sauce Demo:** login and session, product list, sorting, product detail, cart, checkout and order totals, mobile layout | Payment processing, load/performance testing, full accessibility audit |
| **Restful-Booker API:** health check, auth token, create / read / filter / update / partial update / delete booking, input validation | Rate limiting, security testing beyond access control on update/delete |

## 3. Approach
- **Test design:** cases written from user flows and business rules, covering positive, negative and boundary inputs (see `test-cases.csv`, 42 cases).
- **Manual testing:** exploratory sessions plus scripted cases that are not worth automating (cross-browser look, keyboard use, reset app state).
- **UI automation (Playwright):** regression suite for login, inventory, cart and checkout. The same specs run as:
  - `standard_user`: expected to pass (regression baseline)
  - `standard_user` on a Pixel 5 viewport: mobile check
  - `problem_user`: defect-detection run; every failure is reviewed and logged as a bug
- **API testing (Postman + Newman):** functional, schema/contract and negative tests with assertions on status codes, response data, response time and side effects (e.g. "no booking is created").

## 4. Test environment

| Item | Value |
|---|---|
| Web app | https://www.saucedemo.com |
| API | https://restful-booker.herokuapp.com |
| Browsers | Chromium (desktop), Pixel 5 emulation; Firefox and Safari for manual cross-browser checks |
| Tools | Playwright, Postman / Newman (htmlextra report), Git |
| Test users | standard_user, locked_out_user, problem_user (password `secret_sauce`); API admin / password123 |

## 5. Entry and exit criteria
**Entry:** both sites reachable; test data and users available.  
**Exit:** all planned cases executed; every failure either logged as a bug with evidence or explained; no open Critical/High bug without a note on impact.

## 6. Severity definitions

| Severity | Meaning | Example |
|---|---|---|
| Critical | Blocks a core flow, no workaround | Checkout cannot be completed |
| High | Core feature gives wrong result | Wrong product opens, wrong totals |
| Medium | Feature partly wrong, workaround exists | Sorting does not work |
| Low | Cosmetic or minor API/UX issue | Wrong status code with correct behaviour |

## 7. Deliverables
1. This test plan
2. Test cases with status and actual results (`test-cases.csv`)
3. Automated suites (`tests/ui`, `api/`)
4. HTML reports: `reports/ui/index.html`, `reports/api/index.html`
5. Bug reports with steps, expected vs. actual and evidence (`bugs/`)
6. Summary of results (README)

## 8. Risks
- Public demo sites can change or be slow; failures are re-run once before being logged.
- Restful-Booker data is shared and reset periodically; tests create their own uniquely named booking so they do not depend on other data.
