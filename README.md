# QA Portfolio: Web E2E + API Testing

Manual test design, Playwright UI automation and Postman/Newman API testing on two public practice applications:

| Target | What is tested | How |
|---|---|---|
| [Sauce Demo](https://www.saucedemo.com) (web store) | Login, product list, sorting, product detail, cart, checkout totals, mobile layout | Playwright (TypeScript), manual test cases |
| [Restful-Booker](https://restful-booker.herokuapp.com) (REST API) | Auth, create / read / filter / update / delete booking, input validation | Postman collection run with Newman |

**Author:** Muhammad Faqih, QA and security tester (OSCP+). 3+ years of web and API testing, including DAST operations and bug reporting in Jira.

## What is in this repo

```
docs/
  test-plan.md            scope, approach, environments, severity rules
  test-cases.csv          42 test cases (UI + API) with expected result and status
  bug-report-template.md
tests/ui/                 Playwright specs (login, inventory, cart & checkout)
api/                      Postman collection + environment (17 requests, 39 assertions)
bugs/                     12 bug reports from real test-run failures + evidence/
reports/                  HTML reports from the latest run (UI + API)
```

## How the UI suite works
The same specs run as different users, which separates regression from defect hunting:

| Project | Purpose | Expected outcome |
|---|---|---|
| `standard_user` | Regression on desktop Chrome | Pass |
| `standard_user-mobile` | Same flows on a Pixel 5 viewport | Pass |
| `problem_user` | Defect detection | Failures are reviewed and logged as bugs |

Failed tests keep a screenshot, video and Playwright trace as evidence.

## How the API suite works
Each request asserts status code, response data, schema/types and, where relevant, response time and side effects (for example, "no booking is created" after invalid input). Negative tests check that bad input is rejected with `400` and never causes a `5xx`.

## Run it yourself

Requires Node.js 18+.

```bash
npm install
npx playwright install chromium

npm run test:api        # Newman → reports/api/index.html
npm run test:ui:all     # all UI projects in one report → reports/ui/index.html
npm run report:ui       # open the Playwright HTML report

# or one project at a time:
npm run test:ui         # regression (standard_user, desktop + mobile)
npm run test:defects    # defect run (problem_user)
```

## Results (latest run)

Run date: 28 Nov 2026, Chromium on macOS.

| Suite | Passed | Failed | Report |
|---|---|---|---|
| API (Newman), 39 assertions | 27 | 12 | `reports/api/index.html` |
| UI regression (standard_user, desktop + Pixel 5) | 35 | 0 | `reports/ui/index.html` |
| UI defect run (problem_user) | 4 | 10 | `reports/ui/index.html` |

UI: the regression suite passes in full. Every problem_user failure was reviewed and traced to one of 5 UI bugs.

API: every CRUD and access-control check passed (create, read, filter, update, patch, delete, update without token → 403). All 12 failures are in input validation and status codes.

### Bugs found
12 bugs, full reports in [`bugs/`](bugs/README.md):

| Severity | Count | Examples |
|---|---|---|
| Critical | 1 | Typing in Last Name overwrites First Name, so checkout can never be completed |
| High | 4 | Half of "Add to cart" buttons do nothing; wrong product detail opens; missing field returns 500; checkout-before-checkin booking accepted |
| Medium | 5 | Sorting has no effect; broken product images; invalid dates stored as "0NaN-aN-aN" |
| Low | 2 | Wrong password returns 200; DELETE returns 201 |

Note: Sauce Demo's `problem_user` and Restful-Booker contain deliberate defects for testers to find. The value shown here is the test design and the reporting, not the discovery itself.
