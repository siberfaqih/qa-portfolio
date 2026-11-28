# BUG-API-02: Booking with checkout before checkin is accepted

| Field | Value |
|---|---|
| Severity | High |
| Priority | P2 |
| Area | POST /booking |
| Environment | Newman (Postman runtime 7.39), https://restful-booker.herokuapp.com |
| Test case | API-13 |
| Found by | Newman, run of 28 Nov 2026 |
| Status | Open |

## Preconditions
None.

## Steps to reproduce
1. POST /booking with `checkin` 2027-02-10 and `checkout` 2027-02-01.

## Expected result
400 Bad Request; no booking created.

## Actual result
`200 OK`; booking 1397 is created with checkout nine days before checkin.

## Evidence
- `evidence/api-run-2026-11-28.html`, request API-13

## Notes
Impossible stays reach reports and billing.
