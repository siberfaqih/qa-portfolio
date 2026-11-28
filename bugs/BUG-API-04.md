# BUG-API-04: Invalid dates are stored as "0NaN-aN-aN" instead of being rejected

| Field | Value |
|---|---|
| Severity | Medium |
| Priority | P2 |
| Area | POST /booking |
| Environment | Newman (Postman runtime 7.39), https://restful-booker.herokuapp.com |
| Test case | API-15 |
| Found by | Newman, run of 28 Nov 2026 |
| Status | Open |

## Preconditions
None.

## Steps to reproduce
1. POST /booking with `checkin: 2027-13-45` and `checkout: 2027-14-50`.

## Expected result
400 Bad Request; no booking created.

## Actual result
`200 OK`; booking 1404 is stored with both dates as `0NaN-aN-aN`, which breaks any client that reads them.

## Evidence
- `evidence/api-run-2026-11-28.html`, request API-15
