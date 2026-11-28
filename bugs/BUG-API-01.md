# BUG-API-01: Creating a booking without `firstname` returns 500 Internal Server Error

| Field | Value |
|---|---|
| Severity | High |
| Priority | P1 |
| Area | POST /booking |
| Environment | Newman (Postman runtime 7.39), https://restful-booker.herokuapp.com |
| Test case | API-12 |
| Found by | Newman, run of 28 Nov 2026 |
| Status | Open |

## Preconditions
None.

## Steps to reproduce
1. POST /booking with the standard body but without the `firstname` field.

## Expected result
400 Bad Request with a message naming the missing field.

## Actual result
`500 Internal Server Error`, body `Internal Server Error`. Missing input crashes the request instead of being validated.

## Evidence
- `evidence/api-run-2026-11-28.html`, request API-12

## Notes
Server errors on user input also hide real outages in monitoring.
