# BUG-API-05: Non-numeric price is silently saved as null

| Field | Value |
|---|---|
| Severity | Medium |
| Priority | P2 |
| Area | POST /booking |
| Environment | Newman (Postman runtime 7.39), https://restful-booker.herokuapp.com |
| Test case | API-16 |
| Found by | Newman, run of 28 Nov 2026 |
| Status | Open |

## Preconditions
None.

## Steps to reproduce
1. POST /booking with `totalprice: "one hundred"`.

## Expected result
400 Bad Request; no booking created.

## Actual result
`200 OK`; booking 1407 is stored with `totalprice: null`. The caller gets no sign that the price was lost.

## Evidence
- `evidence/api-run-2026-11-28.html`, request API-16
