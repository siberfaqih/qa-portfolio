"""Generates the Restful-Booker Postman collection + environment (run: python3 api/build_collection.py)."""
import json
from pathlib import Path

HERE = Path(__file__).parent
JSON_HEADERS = [
    {"key": "Content-Type", "value": "application/json"},
    {"key": "Accept", "value": "application/json"},
]
AUTH_HEADERS = JSON_HEADERS + [{"key": "Cookie", "value": "token={{token}}"}]

# Shared helpers available to every test script via the collection-level pre-request event.
COLLECTION_PRE = """
// Unique guest name per run so filters and assertions never collide with other users' data
if (!pm.collectionVariables.get('runTag')) {
  pm.collectionVariables.set('runTag', 'QA' + Date.now());
}
""".strip()


def body(d):
    return {"mode": "raw", "raw": json.dumps(d, indent=2), "options": {"raw": {"language": "json"}}}


def url(path):
    parts = [p for p in path.split("?")[0].split("/") if p]
    u = {"raw": "{{baseUrl}}/" + path, "host": ["{{baseUrl}}"], "path": parts}
    if "?" in path:
        q = path.split("?", 1)[1]
        u["query"] = [{"key": kv.split("=")[0], "value": kv.split("=", 1)[1]} for kv in q.split("&")]
    return u


def req(name, method, path, tests, headers=None, data=None, pre=None, description=""):
    item = {
        "name": name,
        "event": [{"listen": "test", "script": {"type": "text/javascript", "exec": tests.strip().splitlines()}}],
        "request": {"method": method, "header": headers or JSON_HEADERS, "url": url(path), "description": description},
    }
    if pre:
        item["event"].insert(0, {"listen": "prerequest", "script": {"type": "text/javascript", "exec": pre.strip().splitlines()}})
    if data is not None:
        item["request"]["body"] = body(data)
    return item


BOOKING = {
    "firstname": "{{runTag}}",
    "lastname": "Tester",
    "totalprice": 150,
    "depositpaid": True,
    "bookingdates": {"checkin": "2027-01-10", "checkout": "2027-01-12"},
    "additionalneeds": "Breakfast",
}

safe_json = "let body; try { body = pm.response.json(); } catch (e) { body = null; }"

items = []

# ---------------- Health & auth ----------------
items.append({"name": "01 Health & auth", "item": [
    req("API-01 Health check responds", "GET", "ping", """
pm.test('API-01 status is 201 (documented health-check response)', () => pm.response.to.have.status(201));
pm.test('API-01 responds in under 2 s', () => pm.expect(pm.response.responseTime).to.be.below(2000));
""", headers=[]),
    req("API-02 Create token with valid credentials", "POST", "auth", f"""
{safe_json}
pm.test('API-02 status is 200', () => pm.response.to.have.status(200));
pm.test('API-02 response contains a non-empty token', () => {{
  pm.expect(body).to.have.property('token');
  pm.expect(body.token).to.be.a('string').and.not.be.empty;
}});
if (body && body.token) pm.environment.set('token', body.token);
""", data={"username": "{{username}}", "password": "{{password}}"}),
    req("API-03 Create token with wrong password", "POST", "auth", f"""
{safe_json}
pm.test('API-03 no token is issued', () => pm.expect(body && body.token).to.be.oneOf([undefined, null, '']));
pm.test('API-03 status is 401 Unauthorized', () => pm.response.to.have.status(401));
""", data={"username": "{{username}}", "password": "wrong-password"}),
]})

# ---------------- Booking CRUD ----------------
items.append({"name": "02 Booking CRUD", "item": [
    req("API-04 Create booking", "POST", "booking", f"""
{safe_json}
const sent = JSON.parse(pm.variables.replaceIn(pm.request.body.raw));
pm.test('API-04 status is 200', () => pm.response.to.have.status(200));
pm.test('API-04 returns a numeric bookingid', () => pm.expect(body.bookingid).to.be.a('number'));
pm.test('API-04 stored booking equals the request', () => pm.expect(body.booking).to.eql(sent));
pm.test('API-04 responds in under 2 s', () => pm.expect(pm.response.responseTime).to.be.below(2000));
if (body && body.bookingid) pm.environment.set('bookingid', body.bookingid);
""", data=BOOKING),
    req("API-05 Get booking by id", "GET", "booking/{{bookingid}}", f"""
{safe_json}
pm.test('API-05 status is 200', () => pm.response.to.have.status(200));
pm.test('API-05 response matches the booking schema', () => {{
  pm.expect(body.firstname).to.be.a('string');
  pm.expect(body.lastname).to.be.a('string');
  pm.expect(body.totalprice).to.be.a('number');
  pm.expect(body.depositpaid).to.be.a('boolean');
  pm.expect(body.bookingdates.checkin).to.match(/^\\d{{4}}-\\d{{2}}-\\d{{2}}$/);
  pm.expect(body.bookingdates.checkout).to.match(/^\\d{{4}}-\\d{{2}}-\\d{{2}}$/);
}});
pm.test('API-05 data is the booking created in API-04', () => {{
  pm.expect(body.firstname).to.eql(pm.collectionVariables.get('runTag'));
  pm.expect(body.totalprice).to.eql(150);
}});
"""),
    req("API-06 Filter bookings by name", "GET", "booking?firstname={{runTag}}&lastname=Tester", f"""
{safe_json}
pm.test('API-06 status is 200', () => pm.response.to.have.status(200));
pm.test('API-06 result includes the new booking', () => {{
  const ids = body.map(b => b.bookingid);
  pm.expect(ids).to.include(Number(pm.environment.get('bookingid')));
}});
"""),
    req("API-07 Update booking (PUT) with token", "PUT", "booking/{{bookingid}}", f"""
{safe_json}
pm.test('API-07 status is 200', () => pm.response.to.have.status(200));
pm.test('API-07 all fields are updated', () => {{
  pm.expect(body.totalprice).to.eql(220);
  pm.expect(body.additionalneeds).to.eql('Late checkout');
  pm.expect(body.bookingdates.checkout).to.eql('2027-01-13');
}});
""", headers=AUTH_HEADERS, data={**BOOKING, "totalprice": 220, "additionalneeds": "Late checkout",
                                 "bookingdates": {"checkin": "2027-01-10", "checkout": "2027-01-13"}}),
    req("API-08 Partial update (PATCH) with token", "PATCH", "booking/{{bookingid}}", f"""
{safe_json}
pm.test('API-08 status is 200', () => pm.response.to.have.status(200));
pm.test('API-08 only the sent field changes', () => {{
  pm.expect(body.lastname).to.eql('Patched');
  pm.expect(body.totalprice).to.eql(220);
  pm.expect(body.firstname).to.eql(pm.collectionVariables.get('runTag'));
}});
""", headers=AUTH_HEADERS, data={"lastname": "Patched"}),
    req("API-09 Update without token is refused", "PUT", "booking/{{bookingid}}", """
pm.test('API-09 status is 403 Forbidden', () => pm.response.to.have.status(403));
""", data=BOOKING),
    req("API-10 Delete booking with token", "DELETE", "booking/{{bookingid}}", """
pm.test('API-10 request succeeds (2xx)', () => pm.expect(pm.response.code).to.be.within(200, 299));
pm.test('API-10 status follows REST convention for delete (200 or 204)', () => pm.expect(pm.response.code).to.be.oneOf([200, 204]));
""", headers=AUTH_HEADERS),
    req("API-11 Deleted booking is gone", "GET", "booking/{{bookingid}}", """
pm.test('API-11 status is 404 Not Found', () => pm.response.to.have.status(404));
"""),
]})

# ---------------- Validation / negative ----------------
neg = []
cases = [
    ("API-12 Create booking without firstname", {k: v for k, v in BOOKING.items() if k != "firstname"},
     "a missing required field is rejected with 400"),
    ("API-13 Create booking with checkout before checkin",
     {**BOOKING, "bookingdates": {"checkin": "2027-02-10", "checkout": "2027-02-01"}},
     "checkout earlier than checkin is rejected with 400"),
    ("API-14 Create booking with negative price", {**BOOKING, "totalprice": -50},
     "a negative totalprice is rejected with 400"),
    ("API-15 Create booking with impossible date", {**BOOKING, "bookingdates": {"checkin": "2027-13-45", "checkout": "2027-14-50"}},
     "an invalid calendar date is rejected with 400"),
    ("API-16 Create booking with price as text", {**BOOKING, "totalprice": "one hundred"},
     "a non-numeric totalprice is rejected with 400"),
]
for name, data, rule in cases:
    tid = name.split(" ")[0]
    neg.append(req(name, "POST", "booking", f"""
{safe_json}
pm.test('{tid} {rule}', () => pm.response.to.have.status(400));
pm.test('{tid} never answers with a server error (5xx)', () => pm.expect(pm.response.code).to.be.below(500));
pm.test('{tid} no booking is created', () => pm.expect(body && body.bookingid).to.be.oneOf([undefined, null]));
""", data=data))
neg.append(req("API-17 Get booking with a non-numeric id", "GET", "booking/abc", """
pm.test('API-17 status is 404 (or 400), not 5xx', () => pm.expect(pm.response.code).to.be.oneOf([400, 404]));
"""))
items.append({"name": "03 Validation & negative", "item": neg})

collection = {
    "info": {
        "name": "Restful-Booker API tests",
        "description": "Functional, contract and negative tests for https://restful-booker.herokuapp.com. "
                       "Run with Newman: npm run test:api",
        "schema": "https://schema.getpostman.com/json/collection/v2.1.0/collection.json",
    },
    "event": [{"listen": "prerequest", "script": {"type": "text/javascript", "exec": COLLECTION_PRE.splitlines()}}],
    "variable": [{"key": "runTag", "value": ""}],
    "item": items,
}
env = {
    "name": "Restful-Booker (public)",
    "values": [
        {"key": "baseUrl", "value": "https://restful-booker.herokuapp.com", "enabled": True},
        {"key": "username", "value": "admin", "enabled": True},
        {"key": "password", "value": "password123", "enabled": True},
        {"key": "token", "value": "", "enabled": True},
        {"key": "bookingid", "value": "", "enabled": True},
    ],
}
(HERE / "restful-booker.postman_collection.json").write_text(json.dumps(collection, indent=2) + "\n")
(HERE / "restful-booker.postman_environment.json").write_text(json.dumps(env, indent=2) + "\n")
print("tests:", sum(len(f["item"]) for f in items), "requests")
