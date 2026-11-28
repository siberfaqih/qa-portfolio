# BUG-API-03: Booking with a negative total price is accepted

| Field | Value |
|---|---|
| Severity | Medium |
| Priority | P2 |
| Area | POST /booking |
| Environment | Newman (Postman runtime 7.39), https://restful-booker.herokuapp.com |
| Test case | API-14 |
| Found by | Newman, run of 28 Nov 2026 |
| Status | Open |

## Preconditions
None.

## Steps to reproduce
1. POST /booking with `totalprice: -50`.

## Expected result
400 Bad Request; no booking created.

## Actual result
`200 OK`; booking 1400 is stored with `totalprice: -50`.

## Evidence
- `evidence/api-run-2026-11-28.html`, request API-14
