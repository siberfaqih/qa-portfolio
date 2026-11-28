"""Builds docs/QA_Portfolio_Summary.pdf and docs/QA_Portfolio_cover.png from the repo's real results."""
import csv
import os
from pathlib import Path
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import mm
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.fonts import addMapping
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image,
                                PageBreak, KeepTogether, Preformatted)
from PIL import Image as PILImage, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
EV = ROOT / "bugs" / "evidence"
OUT = Path(os.environ.get("PDF_OUT", ROOT / "docs" / "QA_Portfolio_Summary.pdf"))
COVER = Path(os.environ.get("COVER_OUT", ROOT / "docs" / "QA_Portfolio_cover.png"))

F = os.environ.get("DEJAVU_DIR", "/usr/share/fonts/truetype/dejavu/").rstrip("/") + "/"
pdfmetrics.registerFont(TTFont("DV", F + "DejaVuSans.ttf"))
pdfmetrics.registerFont(TTFont("DVB", F + "DejaVuSans-Bold.ttf"))
pdfmetrics.registerFont(TTFont("DVM", F + "DejaVuSansMono.ttf"))
addMapping("DV", 0, 0, "DV"); addMapping("DV", 1, 0, "DVB"); addMapping("DV", 0, 1, "DV"); addMapping("DV", 1, 1, "DVB")

INK, MUTED, LINE = colors.HexColor("#1F2937"), colors.HexColor("#6B7280"), colors.HexColor("#E5E7EB")
GREEN, RED, AMBER = "#15803D", "#B91C1C", "#A16207"
SEV = {"Critical": "#B91C1C", "High": "#C2410C", "Medium": "#A16207", "Low": "#4B5563"}

H1 = ParagraphStyle("h1", fontName="DVB", fontSize=20, leading=25, textColor=INK, spaceAfter=3)
H2 = ParagraphStyle("h2", fontName="DVB", fontSize=13, leading=17, textColor=INK, spaceBefore=8, spaceAfter=6)
SUB = ParagraphStyle("sub", fontName="DV", fontSize=11, leading=15, textColor=MUTED, spaceAfter=10)
P = ParagraphStyle("p", fontName="DV", fontSize=10.5, leading=14.5, textColor=INK, spaceAfter=6)
SM = ParagraphStyle("sm", fontName="DV", fontSize=9, leading=12, textColor=MUTED)
C = ParagraphStyle("c", fontName="DV", fontSize=9, leading=11.5, textColor=INK)
CB = ParagraphStyle("cb", fontName="DVB", fontSize=9, leading=11.5, textColor=INK)
LBL = ParagraphStyle("lbl", fontName="DVB", fontSize=9.5, leading=13, textColor=MUTED)
VAL = ParagraphStyle("val", fontName="DV", fontSize=10, leading=13.5, textColor=INK)
CODE = ParagraphStyle("code", fontName="DVM", fontSize=8, leading=10.5, textColor=INK,
                      backColor=colors.HexColor("#F3F4F6"), borderPadding=6, leftIndent=6, rightIndent=6)


def footer(c, d):
    c.saveState(); c.setFont("DV", 8); c.setFillColor(MUTED)
    c.drawString(18 * mm, 10 * mm, "QA portfolio | Sauce Demo (web) + Restful-Booker (API) | Muhammad Faqih | run of 28 Nov 2026")
    c.drawRightString(A4[0] - 18 * mm, 10 * mm, str(d.page)); c.restoreState()


def grid(rows, widths, header=True):
    t = Table(rows, colWidths=widths, repeatRows=1 if header else 0)
    st = [("LINEBELOW", (0, 0), (-1, -1), 0.4, LINE), ("VALIGN", (0, 0), (-1, -1), "TOP"),
          ("TOPPADDING", (0, 0), (-1, -1), 4), ("BOTTOMPADDING", (0, 0), (-1, -1), 4)]
    if header:
        st.append(("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#F3F4F6")))
    t.setStyle(TableStyle(st)); return t


def kv(rows):
    return grid([[Paragraph(k, LBL), Paragraph(v, VAL)] for k, v in rows], [36 * mm, None], header=False)


def shot(path, width=174 * mm, max_h=120 * mm):
    w, h = PILImage.open(path).size
    hh = width * h / w
    if hh > max_h:
        width, hh = width * max_h / hh, max_h
    img = Image(str(path), width=width, height=hh); img.hAlign = "LEFT"; return img


def stat_boxes(items):
    cells = [Paragraph(f'<font size="17"><b>{n}</b></font><br/>{label}', C) for n, label in items]
    t = Table([cells], colWidths=[174 * mm / len(items)] * len(items))
    t.setStyle(TableStyle([("BOX", (0, 0), (-1, -1), 0.6, LINE), ("INNERGRID", (0, 0), (-1, -1), 0.6, LINE),
                           ("TOPPADDING", (0, 0), (-1, -1), 8), ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
                           ("LEFTPADDING", (0, 0), (-1, -1), 8)]))
    return t


cases = list(csv.DictReader(open(ROOT / "docs" / "test-cases.csv")))
n_cases = len(cases)
n_bugs = len(list((ROOT / "bugs").glob("BUG-*.md")))

story = [
    Paragraph("QA Portfolio: Web E2E + API Testing", H1),
    Paragraph("Manual test design, Playwright automation and Postman/Newman API testing", SUB),
    kv([
        ("Web app", "Sauce Demo (saucedemo.com): login, product list, sorting, product detail, cart, checkout"),
        ("API", "Restful-Booker (restful-booker.herokuapp.com): auth, booking CRUD, input validation"),
        ("Tools", "Playwright (TypeScript), Postman + Newman (htmlextra report), Chromium desktop + Pixel 5 emulation; Firefox and WebKit for the 3 manual cases"),
        ("Deliverables", "Test plan, test cases, automated suites, HTML reports, bug reports with evidence"),
        ("Tester", "Muhammad Faqih"),
    ]),
    Spacer(1, 10),
    stat_boxes([(n_cases, "test cases designed"), ("49", "automated UI tests"), ("39", "API assertions"), (n_bugs, "bugs reported")]),
    Spacer(1, 6),
    Paragraph("Results", H2),
    grid([[Paragraph(h, CB) for h in ("Suite", "Passed", "Failed", "What it means")],
          [Paragraph("UI regression (standard_user, desktop + mobile)", C), Paragraph(f'<font color="{GREEN}"><b>35</b></font>', C), Paragraph("0", C),
           Paragraph("Main shopping flow works; suite is stable for re-runs", C)],
          [Paragraph("UI defect run (problem_user)", C), Paragraph("4", C), Paragraph(f'<font color="{RED}"><b>10</b></font>', C),
           Paragraph("Every failure reviewed and traced to 5 bugs", C)],
          [Paragraph("API (Newman)", C), Paragraph("27", C), Paragraph(f'<font color="{RED}"><b>12</b></font>', C),
           Paragraph("All CRUD and access checks pass; failures are validation and status-code bugs (7 bugs)", C)],
          [Paragraph("Manual cases TC-UI-31 to 33 (standard_user; Chromium, Firefox, WebKit)", C), Paragraph("1", C), Paragraph(f'<font color="{RED}"><b>2</b></font>', C),
           Paragraph("Same results in all 3 browsers; keyboard-only use and Reset App State fail (3 bugs)", C)]],
         [70 * mm, 18 * mm, 18 * mm, 68 * mm]),
    Spacer(1, 8),
    Paragraph(
        "Early runs exposed three problems in my own tests, not in the app: two tests read the page before it "
        "had finished loading (one gave false failures, one gave a false pass). I fixed them and re-ran before "
        "logging anything, so every bug below is backed by a repeatable failure with a screenshot, video or "
        "request/response.", P),
    Paragraph("Note: problem_user and Restful-Booker contain deliberate defects for practice. What this sample shows is "
              "the test design, automation and reporting.", SM),
    PageBreak(),
]

# ---------- bug list ----------
story.append(Paragraph("Bugs found", H2))
import re
bug_rows = [[Paragraph(h, CB) for h in ("ID", "Summary", "Severity")]]
for f in sorted((ROOT / "bugs").glob("BUG-*.md"), key=lambda p: (p.stem.startswith("BUG-API"), p.stem)):
    text = f.read_text()
    title = text.splitlines()[0].split(": ", 1)[1]
    sev = re.search(r"\| Severity \| (\w+) \|", text).group(1)
    bug_rows.append([Paragraph(f.stem, C), Paragraph(title.replace("`", ""), C),
                     Paragraph(f'<font color="{SEV[sev]}"><b>{sev}</b></font>', C)])
story += [grid(bug_rows, [26 * mm, 126 * mm, 22 * mm]), Spacer(1, 10)]

story.append(Paragraph("How the tests are organised", H2))
story.append(Paragraph(
    "The same Playwright specs run as three projects: <b>standard_user</b> on desktop and on a Pixel 5 viewport as the "
    "regression suite, and <b>problem_user</b> as a defect-detection run. Tests assert business rules, not fixed "
    "values: for example, the checkout test checks that item total = sum of item prices and total = item total + tax, "
    "using the numbers shown on the page. API tests check status code, body, schema and response time, and negative "
    "tests also confirm that no booking is created and that bad input never causes a 5xx.", P))
sample = [c for c in cases if c["ID"] in ("TC-UI-15", "TC-UI-23", "TC-UI-27", "API-09", "API-13")]
rows = [[Paragraph(h, CB) for h in ("ID", "Test case", "Expected result", "Status")]]
for c in sample:
    color = GREEN if c["Status"] == "Pass" else RED
    rows.append([Paragraph(c["ID"], C), Paragraph(c["Title"], C), Paragraph(c["Expected result"], C),
                 Paragraph(f'<font color="{color}"><b>{c["Status"]}</b></font>', C)])
story += [Paragraph("Sample from the test case sheet", LBL), Spacer(1, 3),
          grid(rows, [18 * mm, 52 * mm, 80 * mm, 24 * mm]), PageBreak()]

# ---------- selected UI bugs ----------
ui = [
    ("BUG-UI-01", "Typing in Last Name overwrites First Name, so checkout can never be completed", "Critical",
     ["Log in as problem_user, add 2 products, start checkout.", "Type \"Rina\" in First Name, then \"Putri\" in Last Name.", "Click Continue."],
     "Both fields keep what was typed; Continue opens the order overview.",
     "First Name becomes \"i\" (the last letter typed), Last Name stays empty, and Continue shows \"Last Name is required\". No order can be placed.",
     "BUG-UI-01_TC-UI-27_last-name-field.png"),
    ("BUG-UI-04", "Half of the \"Add to cart\" buttons do nothing", "High",
     ["Log in as problem_user.", "Click \"Add to cart\" on all 6 products."],
     "Cart badge shows 6; every button changes to \"Remove\".",
     "Badge shows 3. Bolt T-Shirt, Fleece Jacket and the red T-Shirt still show \"Add to cart\" after being clicked.",
     "BUG-UI-04_TC-UI-20_add-to-cart.png"),
    ("BUG-UI-05", "Clicking a product opens a different product's detail page", "High",
     ["Log in as problem_user.", "Click \"Sauce Labs Backpack\"."],
     "The Backpack detail page opens.",
     "The Fleece Jacket detail page opens instead, so a shopper can add the wrong item to the cart.",
     "BUG-UI-05_TC-UI-15_wrong-product.png"),
]
for i, (bid, title, sev, steps, exp, act, img) in enumerate(ui):
    block = [Paragraph(f"{bid}: {title}", H2), kv([
        ("Severity", f'<font color="{SEV[sev]}"><b>{sev}</b></font>'),
        ("Environment", "Chromium, saucedemo.com, user problem_user"),
        ("Steps", "<br/>".join(f"{n}. {s}" for n, s in enumerate(steps, 1))),
        ("Expected", exp), ("Actual", act)]), Spacer(1, 6), Paragraph("Evidence: Playwright failure screenshot", SM), Spacer(1, 3)]
    story.append(KeepTogether(block + [shot(EV / img, max_h=95 * mm)]))
    story.append(Spacer(1, 10) if i == 0 else PageBreak() if i == 1 else Spacer(1, 0))
story.append(PageBreak())

# ---------- selected API bugs ----------
story.append(Paragraph("Selected API bugs", H2))
api = [
    ("BUG-API-01", "Creating a booking without firstname returns 500", "High",
     'POST /booking\n{ "lastname": "Tester", "totalprice": 150, "depositpaid": true,\n  "bookingdates": {...}, "additionalneeds": "Breakfast" }',
     "HTTP/1.1 500 Internal Server Error\nInternal Server Error",
     "Expected 400 with a message naming the missing field."),
    ("BUG-API-02", "Booking with checkout before checkin is accepted", "High",
     'POST /booking\n{ ..., "bookingdates": { "checkin": "2027-02-10", "checkout": "2027-02-01" } }',
     'HTTP/1.1 200 OK\n{ "bookingid": 1397, "booking": { ..., "bookingdates":\n  { "checkin": "2027-02-10", "checkout": "2027-02-01" } } }',
     "Expected 400 and no booking created."),
    ("BUG-API-04", "Invalid dates are stored as \"0NaN-aN-aN\"", "Medium",
     'POST /booking\n{ ..., "bookingdates": { "checkin": "2027-13-45", "checkout": "2027-14-50" } }',
     'HTTP/1.1 200 OK\n{ "bookingid": 1404, "booking": { ..., "bookingdates":\n  { "checkin": "0NaN-aN-aN", "checkout": "0NaN-aN-aN" } } }',
     "Expected 400. The stored value breaks any client that reads the dates."),
]
for bid, title, sev, req, resp, note in api:
    story.append(KeepTogether([
        Paragraph(f'{bid}: {title}  <font color="{SEV[sev]}" size="9">({sev})</font>', ParagraphStyle("h3", parent=H2, fontSize=11.5, leading=15)),
        Paragraph("Request", LBL), Preformatted(req, CODE), Spacer(1, 5),
        Paragraph("Actual response", LBL), Preformatted(resp, CODE), Spacer(1, 4),
        Paragraph(note, P)]))
story.append(Paragraph("Release recommendation", H2))
story.append(grid([[Paragraph(h, CB) for h in ("System", "Verdict", "Reason")],
    [Paragraph("Sauce Demo (problem_user build)", C), Paragraph(f'<font color="{RED}"><b>Not ready</b></font>', C),
     Paragraph("BUG-UI-01 (Critical) blocks every order; BUG-UI-04 and BUG-UI-05 make customers buy the wrong items or nothing", C)],
    [Paragraph("Sauce Demo (standard_user build)", C), Paragraph(f'<font color="{AMBER}"><b>Conditional</b></font>', C),
     Paragraph("Ready once BUG-UI-07 (High) is fixed: keyboard users cannot open the cart. Regression 35/35, same in Chromium, Firefox, WebKit. BUG-UI-06 and 08 can wait", C)],
    [Paragraph("Restful-Booker API", C), Paragraph(f'<font color="{RED}"><b>Not ready</b></font>', C),
     Paragraph("Core CRUD works, but invalid input causes a 500 or is stored as bad data (BUG-API-01 to 05)", C)]],
    [48 * mm, 28 * mm, 98 * mm]))
story.append(Paragraph("Limitations of this round", H2))
for t in ["Automated suites: Chromium only (desktop, Pixel 5 emulation). Manual cases: Playwright's Chromium, Firefox and WebKit. Real Safari, Chrome and phones not tested.",
          "The 3 manual cases were run with scripted browser input (Playwright), not by hand; no screen reader was used.",
          "Bugs could not be retested after a fix: these public practice apps do not change.",
          "Out of scope: performance/load, full accessibility audit, payment processing."]:
    story.append(Paragraph("• " + t, ParagraphStyle("li", parent=P, fontSize=9.5, leading=12.5, spaceAfter=2)))
story.append(Spacer(1, 4))
story.append(Paragraph(f"All {n_bugs} bug reports, the HTML test reports, the test plan and the full test case sheet are in the "
                       "qa-portfolio repository.", SM))

doc = SimpleDocTemplate(str(OUT), pagesize=A4, leftMargin=18 * mm, rightMargin=18 * mm, topMargin=18 * mm,
                        bottomMargin=18 * mm, title="QA Portfolio - Web E2E + API Testing", author="Muhammad Faqih")
doc.build(story, onFirstPage=footer, onLaterPages=footer)

# ---------- cover 1000x750 ----------
W, H = 1000, 750
im = Image_ = PILImage.new("RGB", (W, H), "#F8FAFC"); d = ImageDraw.Draw(im)
fb = lambda s: ImageFont.truetype(F + "DejaVuSans-Bold.ttf", s); fr = lambda s: ImageFont.truetype(F + "DejaVuSans.ttf", s)
d.rectangle([0, 0, W, 12], fill="#15803D")
d.text((60, 56), "QA Portfolio", font=fb(54), fill="#111827")
d.text((60, 128), "Web E2E (Playwright) + API testing (Postman/Newman)", font=fr(26), fill="#4B5563")
x = 60
for n, l, col in [(str(n_cases), "test cases", "#111827"), ("35/35", "regression pass", "#15803D"), ("39", "API assertions", "#111827"), (str(n_bugs), "bugs reported", "#B91C1C")]:
    d.rounded_rectangle([x, 196, x + 200, 316], 14, fill="white", outline="#E5E7EB", width=2)
    d.text((x + 20, 210), n, font=fb(44), fill=col); d.text((x + 20, 272), l, font=fr(21), fill="#4B5563"); x += 220
y = 366
for t in ["Test plan and test case sheet", "Automated checkout totals, sorting, cart and login rules",
          "API CRUD, schema and negative tests", "Bug reports with steps, expected vs. actual and evidence"]:
    d.ellipse([62, y + 10, 74, y + 22], fill="#15803D"); d.text((92, y), t, font=fr(27), fill="#1F2937"); y += 56
d.text((60, H - 70), "Muhammad Faqih  |  Manual QA · Test automation · API testing", font=fr(22), fill="#6B7280")
im.save(COVER)
print(OUT, COVER)
