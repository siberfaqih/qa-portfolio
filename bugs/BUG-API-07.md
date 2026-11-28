# BUG-API-07: DELETE /booking/{id} returns 201 Created

| Field | Value |
|---|---|
| Severity | Low |
| Priority | P3 |
| Area | DELETE /booking/{id} |
| Environment | Newman (Postman runtime 7.39), https://restful-booker.herokuapp.com |
| Test case | API-10 |
| Found by | Newman, run of 28 Nov 2026 |
| Status | Open |

## Preconditions
Valid token; an existing booking.

## Steps to reproduce
1. DELETE /booking/{id} with the token cookie.
2. GET the same booking.

## Expected result
200 OK or 204 No Content; booking gone.

## Actual result
`201 Created`. The booking is deleted (GET returns 404, API-11 passes), but 201 means "resource created", which is misleading for clients.

## Evidence
- `evidence/api-run-2026-11-28.html`, requests API-10 and API-11

## Notes
Behaviour correct, status code wrong.
