# BUG-API-06: Wrong password on /auth returns 200 OK instead of 401

| Field | Value |
|---|---|
| Severity | Low |
| Priority | P3 |
| Area | POST /auth |
| Environment | Newman (Postman runtime 7.39), https://restful-booker.herokuapp.com |
| Test case | API-03 |
| Found by | Newman, run of 28 Nov 2026 |
| Status | Open |

## Preconditions
None.

## Steps to reproduce
1. POST /auth with `username: admin`, `password: wrong-password`.

## Expected result
401 Unauthorized (no token).

## Actual result
`200 OK` with body `{"reason":"Bad credentials"}`. No token is issued (correct), but clients that check the status code treat the failed login as a success.

## Evidence
- `evidence/api-run-2026-11-28.html`, request API-03
