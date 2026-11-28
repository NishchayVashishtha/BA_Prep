"""Generate the guided-exercise workbooks for M4 (fictional data, live formulas in the solved files).

Run: .venv/bin/python scripts/gen_excel.py
Writes public/downloads/m4-excel-core-functions-{starter,solved}.xlsx,
        public/downloads/m4-excel-finance-functions-{starter,solved}.xlsx, and
        public/downloads/m4-excel-guided-dcf-build-{starter,solved}.xlsx

Convention in every workbook: blue font = hard-coded input, black font = formula, green font = link from another
sheet, yellow fill = answer cell the learner fills (starter) / the formula that fills it (solved).
Every solved check is asserted against an independent Python recomputation, and (if LibreOffice is installed)
the solved file is recalculated headlessly and every Checks row must read PASS.
"""
import datetime as dt
import math
import os
import random
import shutil
import subprocess
import sys
import tempfile

import openpyxl
from openpyxl.styles import Alignment, Font, PatternFill, Border, Side
from openpyxl.utils import get_column_letter as L

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from solvers import *  # noqa: E402,F401

OUT = os.path.join(HERE, "..", "public", "downloads")
os.makedirs(OUT, exist_ok=True)

BLUE = Font(name="Calibri", color="0000FF")
BLACK = Font(name="Calibri", color="000000")
GREEN = Font(name="Calibri", color="007A33")
BOLD = Font(name="Calibri", bold=True)
TITLE = Font(name="Calibri", bold=True, size=14)
HDR_FILL = PatternFill("solid", fgColor="DDEBF7")
ANS_FILL = PatternFill("solid", fgColor="FFF2CC")
THIN = Side(style="thin", color="BBBBBB")
BOX = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)


class Book:
    """One workbook definition rendered twice (starter / solved)."""

    def __init__(self, name, title, solved):
        self.name, self.title, self.solved = name, title, solved
        self.wb = openpyxl.Workbook()
        self.wb.remove(self.wb.active)
        self.sheet_notes = []   # (sheet, blurb)
        self.checks = []        # (sheet, label, cell, expected, tol)

    # ---- helpers -------------------------------------------------------------------------------------------
    def sheet(self, name, title, task, blurb):
        ws = self.wb.create_sheet(name)
        ws["A1"] = title
        ws["A1"].font = TITLE
        ws["A2"] = task
        ws["A2"].alignment = Alignment(wrap_text=True, vertical="top")
        ws.merge_cells("A2:H2")
        ws.row_dimensions[2].height = 48
        ws.column_dimensions["A"].width = 24
        for c in "BCDEFGHIJ":
            ws.column_dimensions[c].width = 16
        self.sheet_notes.append((name, blurb))
        return ws

    def inp(self, ws, ref, value, fmt=None):
        ws[ref] = value
        ws[ref].font = BLUE
        if fmt:
            ws[ref].number_format = fmt

    def hdr(self, ws, row, col, labels):
        for i, t in enumerate(labels):
            c = ws.cell(row=row, column=col + i, value=t)
            c.font = BOLD
            c.fill = HDR_FILL
            c.border = BOX
            c.alignment = Alignment(wrap_text=True, horizontal="center")

    def ans(self, ws, ref, formula, expected=None, label=None, tol=1e-6, fmt=None, link=False):
        """Answer cell: formula in solved file, empty yellow cell in starter. Registers a check."""
        c = ws[ref]
        c.fill = ANS_FILL
        c.border = BOX
        c.font = GREEN if link else BLACK
        if fmt:
            c.number_format = fmt
        if self.solved:
            c.value = formula
        if expected is not None:
            self.checks.append((ws.title, label or ref, ref, expected, tol))

    def label(self, ws, ref, text, bold=False):
        ws[ref] = text
        if bold:
            ws[ref].font = BOLD

    # ---- final sheets --------------------------------------------------------------------------------------
    def finish(self, instructions):
        ws = self.wb.create_sheet("Instructions", 0)
        ws.column_dimensions["A"].width = 34
        ws.column_dimensions["B"].width = 95
        ws["A1"] = self.title + (" - SOLVED" if self.solved else " - STARTER")
        ws["A1"].font = TITLE
        r = 3
        for line in instructions:
            ws.cell(row=r, column=1, value=line[0]).font = BOLD
            c = ws.cell(row=r, column=2, value=line[1])
            c.alignment = Alignment(wrap_text=True, vertical="top")
            r += 1
        r += 1
        ws.cell(row=r, column=1, value="Colour code").font = BOLD
        r += 1
        legend = [("Blue font", "Hard-coded input (assumption or raw data)", BLUE, None),
                  ("Black font", "Formula - never overwrite a formula with a typed number", BLACK, None),
                  ("Green font", "Link pulled from another sheet", GREEN, None),
                  ("Yellow fill", "Answer cell: you fill it in (starter) / formula already filled (solved)", BLACK, ANS_FILL)]
        for a, b, f, fill in legend:
            ca = ws.cell(row=r, column=1, value=a)
            ca.font = f
            if fill:
                ca.fill = fill
            ws.cell(row=r, column=2, value=b)
            r += 1
        r += 1
        ws.cell(row=r, column=1, value="Sheets").font = BOLD
        r += 1
        for n, b in self.sheet_notes:
            ws.cell(row=r, column=1, value=n)
            c = ws.cell(row=r, column=2, value=b)
            c.alignment = Alignment(wrap_text=True, vertical="top")
            r += 1
        ws.cell(row=r + 1, column=1, value="Fictional data").font = BOLD
        ws.cell(row=r + 1, column=2, value="All companies, people and numbers are invented for practice. Amounts in rupees unless a header says crore or lakh.")

        ck = self.wb.create_sheet("Checks")
        ck.column_dimensions["A"].width = 16
        ck.column_dimensions["B"].width = 34
        for c in "CDEF":
            ck.column_dimensions[c].width = 18
        ck["A1"] = "Checks: every answer cell vs the expected value (computed independently in Python)"
        ck["A1"].font = TITLE
        self.hdr(ck, 3, 1, ["Sheet", "Item", "Your value", "Expected", "Abs diff", "Status"])
        for i, (sh, lab, cell, exp, tol) in enumerate(self.checks):
            row = 4 + i
            ck.cell(row=row, column=1, value=sh)
            ck.cell(row=row, column=2, value=lab)
            c = ck.cell(row=row, column=3, value=f"=IF(ISBLANK('{sh}'!{cell}),\"\",'{sh}'!{cell})")
            c.font = GREEN
            e = ck.cell(row=row, column=4, value=exp)
            e.font = BLUE
            ck.cell(row=row, column=5, value=f"=IF(C{row}=\"\",\"\",ABS(C{row}-D{row}))")
            ck.cell(row=row, column=6, value=f"=IF(C{row}=\"\",\"TODO\",IF(ISNUMBER(E{row}),IF(E{row}<={tol},\"PASS\",\"FAIL\"),\"FAIL\"))")
        last = 3 + len(self.checks)
        ck.cell(row=last + 2, column=1, value="Passed").font = BOLD
        ck.cell(row=last + 2, column=3, value=f"=COUNTIF(F4:F{last},\"PASS\")")
        ck.cell(row=last + 3, column=1, value="Total").font = BOLD
        ck.cell(row=last + 3, column=3, value=len(self.checks))
        self.n_checks = len(self.checks)

    def save(self):
        kind = "solved" if self.solved else "starter"
        path = os.path.join(OUT, f"{self.name}-{kind}.xlsx")
        self.wb.save(path)
        return path


# ======================================================================================================
# CORE FUNCTIONS WORKBOOK
# ======================================================================================================
PRODUCTS = [("P101", "Tulsi Tea 250g", "Beverages", 180), ("P102", "Masala Chai 500g", "Beverages", 320),
            ("P103", "Basmati Rice 5kg", "Staples", 640), ("P104", "Sunflower Oil 1L", "Staples", 155),
            ("P105", "Ragi Flour 1kg", "Staples", 85), ("P106", "Mixed Pickle 400g", "Condiments", 140),
            ("P107", "Peanut Chikki 200g", "Snacks", 70), ("P108", "Namkeen Mix 400g", "Snacks", 120)]

APPLICANTS = [("Aarav", 782, 14.0, 22000), ("Bhavna", 716, 8.5, 18000), ("Chirag", 655, 6.0, 9000),
              ("Devika", 801, 25.0, 40000), ("Esha", 690, 9.0, 0), ("Farhan", 745, 5.5, 12000),
              ("Gauri", 610, 7.0, 15000), ("Harsh", 720, 12.0, 30000)]


def sales_rows():
    rng = random.Random(20261128)
    regions = ["North", "South", "East", "West"]
    prods = [("Basic", 450), ("Pro Plan", 900), ("Pro Max", 1500)]
    rows = []
    for i in range(30):
        reg = regions[i % 4]
        p, price = prods[rng.randrange(3)]
        m = dt.date(2026, 1 + (i * 7 + rng.randrange(3)) % 6, 1)
        units = rng.randrange(20, 140)
        rows.append((reg, p, m, units, units * price))
    return rows


def build_core(solved):
    b = Book("m4-excel-core-functions", "M4 Excel Core Functions - guided exercises", solved)
    sales = sales_rows()

    # ---- Ex1 Lookups
    ws = b.sheet("Ex1_Lookups", "Exercise 1 - Lookups",
                 "Look up prices from the product table in three ways. Table is A5:D12. Request IDs are in F5:F8 (F8 does not exist). "
                 "Fill the yellow cells: XLOOKUP, INDEX+MATCH, VLOOKUP (exact match), and XLOOKUP with a not-found message.",
                 "XLOOKUP, INDEX-MATCH, VLOOKUP exact match, not-found handling, two-way lookup")
    b.hdr(ws, 4, 1, ["ID", "Product", "Category", "Price (Rs)"])
    for i, p in enumerate(PRODUCTS):
        for j, v in enumerate(p):
            b.inp(ws, f"{L(1 + j)}{5 + i}", v)
    b.hdr(ws, 4, 6, ["Request ID", "XLOOKUP price", "INDEX-MATCH price", "VLOOKUP price", "XLOOKUP not-found"])
    reqs = ["P103", "P107", "P101", "P999"]
    price = {p[0]: p[3] for p in PRODUCTS}
    for i, rq in enumerate(reqs):
        r = 5 + i
        b.inp(ws, f"F{r}", rq)
        if rq in price:
            b.ans(ws, f"G{r}", f'=_xlfn.XLOOKUP(F{r},$A$5:$A$12,$D$5:$D$12)', price[rq], f"XLOOKUP {rq}")
            b.ans(ws, f"H{r}", f'=INDEX($D$5:$D$12,MATCH(F{r},$A$5:$A$12,0))', price[rq], f"INDEX-MATCH {rq}")
            b.ans(ws, f"I{r}", f'=VLOOKUP(F{r},$A$5:$D$12,4,FALSE)', price[rq], f"VLOOKUP {rq}")
        b.ans(ws, f"J{r}", f'=_xlfn.XLOOKUP(F{r},$A$5:$A$12,$D$5:$D$12,-1)', price.get(rq, -1), f"XLOOKUP not-found {rq}")
    b.label(ws, "F10", "Two-way lookup: price of the product in category (F11) with name (F12) using INDEX+MATCH", True)
    b.inp(ws, "F11", "Staples")
    b.inp(ws, "F12", "Ragi Flour 1kg")
    b.ans(ws, "G13", '=INDEX($D$5:$D$12,MATCH(1,($C$5:$C$12=F11)*($B$5:$B$12=F12),0))', 85, "Two-way INDEX-MATCH")
    b.label(ws, "F13", "Answer:")
    b.label(ws, "A14", "Hint for the two-way lookup: MATCH(1, (cond1)*(cond2), 0) is an array formula; in Excel 365 it just works.")

    # ---- Ex2 Logic
    ws = b.sheet("Ex2_Logic", "Exercise 2 - IF, IFS, AND, IFERROR",
                 "Loan screening. Band: score 750 or more = A, 700 or more = B, 650 or more = C, else D (use IFS). "
                 "Eligible = YES if band is A or B AND annual income (Rs lakh) is at least 6, else NO. "
                 "FOIR % = existing EMI / monthly income x 100 (use IFERROR to return 0 if income is 0).",
                 "IFS, IF with AND, IFERROR, percentage maths")
    b.hdr(ws, 4, 1, ["Applicant", "Score", "Income (Rs lakh p.a.)", "Existing EMI (Rs/month)", "Band", "Eligible", "FOIR %"])
    for i, (n, s, inc, emi_) in enumerate(APPLICANTS):
        r = 5 + i
        for j, v in enumerate([n, s, inc, emi_]):
            b.inp(ws, f"{L(1 + j)}{r}", v)
        band = "A" if s >= 750 else "B" if s >= 700 else "C" if s >= 650 else "D"
        elig = "YES" if band in "AB" and inc >= 6 else "NO"
        foir = emi_ / (inc * 100000 / 12) * 100
        b.ans(ws, f"E{r}", f'=_xlfn.IFS(B{r}>=750,"A",B{r}>=700,"B",B{r}>=650,"C",TRUE,"D")', None)
        b.ans(ws, f"F{r}", f'=IF(AND(OR(E{r}="A",E{r}="B"),C{r}>=6),"YES","NO")', None)
        b.ans(ws, f"G{r}", f'=IFERROR(D{r}/(C{r}*100000/12)*100,0)', foir, f"FOIR % {n}", 1e-6, "0.00")
        # text answers checked through numeric proxies below
    n_a = sum(1 for (_, s, inc, _e) in APPLICANTS if s >= 700 and inc >= 6)
    b.label(ws, "A14", "Count of YES (Eligible):", True)
    b.ans(ws, "B14", '=COUNTIF(F5:F12,"YES")', n_a, "Count eligible")
    b.label(ws, "A15", "Average score of eligible applicants:", True)
    avg_elig = sum(s for (_, s, inc, _e) in APPLICANTS if s >= 700 and inc >= 6) / n_a
    b.ans(ws, "B15", '=AVERAGEIFS(B5:B12,F5:F12,"YES")', avg_elig, "Avg score eligible", 1e-6, "0.0")
    b.label(ws, "A16", "Count of band C or D:", True)
    n_cd = sum(1 for (_, s, _i, _e) in APPLICANTS if s < 700 and s < 700) - sum(1 for (_, s, _i, _e) in APPLICANTS if 700 > s >= 650 and False)
    n_cd = sum(1 for (_, s, _i, _e) in APPLICANTS if s < 700 and (s >= 650 or s < 650) and s < 700)
    # bands C or D means score less than 700 -> count via COUNTIFS on text bands
    n_cd = sum(1 for (_, s, _i, _e) in APPLICANTS if s < 700)
    b.ans(ws, "B16", '=COUNTIF(E5:E12,"C")+COUNTIF(E5:E12,"D")', n_cd, "Count band C or D")

    # ---- Ex3 Conditional sums
    ws = b.sheet("Ex3_Conditional", "Exercise 3 - SUMIFS, COUNTIFS, AVERAGEIFS",
                 "Sales log in A5:E34 (Region, Product, Month, Units, Revenue in Rs). Fill the yellow cells in column H. "
                 "Remember: in SUMIFS the sum_range comes FIRST. Month cells are real dates (1st of month).",
                 "SUMIFS, COUNTIFS, AVERAGEIFS, date and wildcard criteria")
    b.hdr(ws, 4, 1, ["Region", "Product", "Month", "Units", "Revenue (Rs)"])
    for i, (reg, p, m, u, rev) in enumerate(sales):
        r = 5 + i
        b.inp(ws, f"A{r}", reg)
        b.inp(ws, f"B{r}", p)
        b.inp(ws, f"C{r}", m, "mmm-yy")
        b.inp(ws, f"D{r}", u)
        b.inp(ws, f"E{r}", rev, "#,##0")
    rng_ = lambda col: f"${col}$5:${col}$34"
    Q = [
        ("Total revenue, North region", f'=SUMIFS({rng_("E")},{rng_("A")},"North")',
         sum(x[4] for x in sales if x[0] == "North")),
        ("Revenue: South AND product Pro Plan", f'=SUMIFS({rng_("E")},{rng_("A")},"South",{rng_("B")},"Pro Plan")',
         sum(x[4] for x in sales if x[0] == "South" and x[1] == "Pro Plan")),
        ("Number of sales rows with Units 100 or more", f'=COUNTIFS({rng_("D")},">=100")',
         sum(1 for x in sales if x[3] >= 100)),
        ("Average revenue per row, East region", f'=AVERAGEIFS({rng_("E")},{rng_("A")},"East")',
         (lambda v: sum(v) / len(v))([x[4] for x in sales if x[0] == "East"])),
        ("Revenue in Jan-Mar 2026 (date criteria)",
         f'=SUMIFS({rng_("E")},{rng_("C")},">="&DATE(2026,1,1),{rng_("C")},"<="&DATE(2026,3,31))',
         sum(x[4] for x in sales if x[2] <= dt.date(2026, 3, 31))),
        ("Units of any product starting with Pro (wildcard)", f'=SUMIFS({rng_("D")},{rng_("B")},"Pro*")',
         sum(x[3] for x in sales if x[1].startswith("Pro"))),
        ("Count rows, West region and Units 50 or more", f'=COUNTIFS({rng_("A")},"West",{rng_("D")},">=50")',
         sum(1 for x in sales if x[0] == "West" and x[3] >= 50)),
    ]
    b.hdr(ws, 4, 7, ["Question", "", "", "Answer"])
    for i, (q, f, e) in enumerate(Q):
        r = 5 + i
        ws[f"G{r}"] = q
        b.ans(ws, f"J{r}", f, e, q, 1e-6, "#,##0.00")
    ws.column_dimensions["G"].width = 46

    # ---- Ex4 Text and dates
    ws = b.sheet("Ex4_Text_Dates", "Exercise 4 - Text and date functions",
                 "Clean the messy invoice codes in A5:A8 (TRIM, UPPER), split them with LEFT/MID/RIGHT, and do date arithmetic. "
                 "Dates are real Excel dates; Excel stores them as serial numbers.",
                 "TRIM, UPPER, LEFT, MID, LEN, FIND, TEXT, DATE, EOMONTH, DATEDIF, NETWORKDAYS, financial year")
    codes = ["  kav-2024-0381 ", "  sah-2025-0042", "kav-2025-1190  ", " him-2026-0007 "]
    b.hdr(ws, 4, 1, ["Raw code", "Clean (TRIM+UPPER)", "Prefix (LEFT 3)", "Year (MID, number)", "Serial (RIGHT 4, number)"])
    for i, c in enumerate(codes):
        r = 5 + i
        b.inp(ws, f"A{r}", c)
        cl = c.strip().upper()
        ws[f"B{r}"].fill = ANS_FILL
        if solved:
            ws[f"B{r}"] = f"=UPPER(TRIM(A{r}))"
        b.ans(ws, f"C{r}", f"=LEFT(B{r},3)", None)
        b.ans(ws, f"D{r}", f"=VALUE(MID(B{r},5,4))", int(cl[4:8]), f"Year of code {i + 1}")
        b.ans(ws, f"E{r}", f"=VALUE(RIGHT(B{r},4))", int(cl[-4:]), f"Serial of code {i + 1}")
    b.label(ws, "A11", "Start date", True)
    b.inp(ws, "B11", dt.date(2026, 1, 15), "dd-mmm-yyyy")
    b.label(ws, "A12", "End date", True)
    b.inp(ws, "B12", dt.date(2026, 11, 27), "dd-mmm-yyyy")
    s, e_ = dt.date(2026, 1, 15), dt.date(2026, 11, 27)
    serial = lambda d: (d - dt.date(1899, 12, 30)).days
    b.label(ws, "A14", "Calendar days between (end - start)")
    b.ans(ws, "B14", "=B12-B11", (e_ - s).days, "Days between")
    b.label(ws, "A15", "Complete months (DATEDIF m)")
    b.ans(ws, "B15", '=DATEDIF(B11,B12,"m")', 10, "Complete months")
    b.label(ws, "A16", "Month-end of start (EOMONTH, serial)")
    b.ans(ws, "B16", "=EOMONTH(B11,0)", serial(dt.date(2026, 1, 31)), "EOMONTH serial", 0, "dd-mmm-yyyy")
    b.label(ws, "A17", "Working days (NETWORKDAYS, no holidays)")
    wd = sum(1 for k in range((e_ - s).days + 1) if (s + dt.timedelta(days=k)).weekday() < 5)
    b.ans(ws, "B17", "=NETWORKDAYS(B11,B12)", wd, "Working days")
    b.label(ws, "A18", "Start of Indian financial year of end date")
    b.ans(ws, "B18", "=DATE(YEAR(B12)-(MONTH(B12)<4),4,1)", serial(dt.date(2026, 4, 1)), "FY start serial", 0, "dd-mmm-yyyy")
    b.label(ws, "A19", "Date 90 days after end (serial)")
    b.ans(ws, "B19", "=B12+90", serial(e_ + dt.timedelta(days=90)), "End + 90", 0, "dd-mmm-yyyy")

    # ---- Ex5 References
    ws = b.sheet("Ex5_Refs", "Exercise 5 - Absolute and relative references",
                 "Fill the grid C7:F10 with ONE formula copied across and down: price x quantity x (1 + GST). "
                 "GST rate sits in B3 (an input). Use a mixed reference so the same formula works in every cell.",
                 "Relative, absolute and mixed references (F4), single-formula grids")
    b.label(ws, "A3", "GST rate", True)
    b.inp(ws, "B3", 0.18, "0%")
    b.hdr(ws, 6, 1, ["Price (Rs)", "Quantity ->"])
    qtys = [10, 25, 50, 100]
    prices = [120, 250, 480, 900]
    for j, q in enumerate(qtys):
        b.inp(ws, f"{L(3 + j)}6", q)
    for i, p in enumerate(prices):
        b.inp(ws, f"A{7 + i}", p)
        for j, q in enumerate(qtys):
            ref = f"{L(3 + j)}{7 + i}"
            b.ans(ws, ref, f"=$A{7 + i}*{L(3 + j)}$6*(1+$B$3)", p * q * 1.18, f"Grid {p}x{q}", 1e-6, "#,##0.00")
    b.label(ws, "A12", "Total of grid", True)
    b.ans(ws, "B12", "=SUM(C7:F10)", sum(p * q * 1.18 for p in prices for q in qtys), "Grid total", 1e-6, "#,##0.00")
    b.label(ws, "A13", "What breaks if you copy =A7*C6*(1+B3) instead? (answer for yourself; rows and columns drift.)")

    # ---- Ex6 Pivot
    ws = b.sheet("Ex6_Pivot", "Exercise 6 - Pivot table vs SUMIFS",
                 "Copy the sales log (Ex3_Conditional A4:E34) into a new sheet, press Ctrl+T, then Insert > PivotTable: Rows = Region, "
                 "Columns = Product, Values = Sum of Revenue. Compare with the SUMIFS cross-tab below (yellow cells).",
                 "Pivot table build steps and a formula cross-check of the pivot's numbers")
    regs = ["North", "South", "East", "West"]
    prods = ["Basic", "Pro Plan", "Pro Max"]
    b.hdr(ws, 4, 1, ["Region \\ Product"] + prods + ["Total"])
    for i, rg in enumerate(regs):
        r = 5 + i
        b.inp(ws, f"A{r}", rg)
        for j, pr in enumerate(prods):
            col = L(2 + j)
            exp = sum(x[4] for x in sales if x[0] == rg and x[1] == pr)
            b.inp(ws, f"{col}4", pr)
            b.ans(ws, f"{col}{r}",
                  f"=SUMIFS(Ex3_Conditional!$E$5:$E$34,Ex3_Conditional!$A$5:$A$34,$A{r},Ex3_Conditional!$B$5:$B$34,{col}$4)",
                  exp, f"{rg} x {pr}", 1e-6, "#,##0", link=True)
        b.ans(ws, f"E{r}", f"=SUM(B{r}:D{r})", sum(x[4] for x in sales if x[0] == rg), f"Total {rg}", 1e-6, "#,##0")
    b.label(ws, "A9", "Grand total", True)
    tot = sum(x[4] for x in sales)
    b.ans(ws, "E9", "=SUM(E5:E8)", tot, "Grand total", 1e-6, "#,##0")
    b.label(ws, "A10", "Pivot grand total must equal this number; if not, check for blanks or text numbers in the source.")
    return b, [
        ("Purpose", "Six guided exercises on the Excel functions asked most often in analyst tests. Work sheet by sheet; do not open the solved file until you have tried."),
        ("How to use", "Starter: fill every yellow cell with a formula (no typed numbers). Open the Checks sheet to see PASS / FAIL against the expected values."),
        ("Data", "Fictional: a snack-and-staples product list, loan applicants and a 30-row sales log."),
        ("Pivot note", "Pivot tables cannot be pre-built by script; Ex6 gives the steps and a SUMIFS cross-tab to verify your pivot."),
    ]


# ======================================================================================================
# FINANCE FUNCTIONS WORKBOOK
# ======================================================================================================
def build_fin(solved):
    b = Book("m4-excel-finance-functions", "M4 Excel Finance Functions - guided exercises", solved)

    # ---- Ex1 NPV
    flows = [-120, 30, 40, 50, 60, 45]
    dates = [dt.date(2026, 4, 1), dt.date(2027, 3, 31), dt.date(2028, 3, 31), dt.date(2029, 3, 31),
             dt.date(2030, 3, 31), dt.date(2031, 3, 31)]
    rate = 0.12
    ws = b.sheet("Ex1_NPV", "Exercise 1 - NPV vs XNPV (Rs crore)",
                 "Kaveri Textiles Ltd is considering a new line: outlay at t=0 then five annual inflows (B6:B11 with year-ends in C6:C11). "
                 "Fill: (a) the WRONG NPV that treats t=0 as year 1; (b) the RIGHT NPV; (c) XNPV using the dates; (d) profitability index.",
                 "NPV off-by-one trap, XNPV with dates, profitability index")
    b.label(ws, "A3", "Discount rate", True)
    b.inp(ws, "B3", rate, "0.0%")
    b.hdr(ws, 5, 1, ["Year t", "Cash flow", "Date"])
    for i, (f, d) in enumerate(zip(flows, dates)):
        b.inp(ws, f"A{6 + i}", i)
        b.inp(ws, f"B{6 + i}", f)
        b.inp(ws, f"C{6 + i}", d, "dd-mmm-yyyy")
    wrong = sum(f / (1 + rate) ** (t + 1) for t, f in enumerate(flows))
    right = npv(rate, flows)
    assert abs(wrong - right / (1 + rate)) < 1e-9
    xn = sum(f / (1 + rate) ** ((d - dates[0]).days / 365) for f, d in zip(flows, dates))
    b.label(ws, "A13", "(a) Wrong NPV: =NPV(rate, all six flows)")
    b.ans(ws, "B13", "=NPV(B3,B6:B11)", wrong, "Wrong NPV (off by one)", 1e-6, "0.00")
    b.label(ws, "A14", "(b) Right NPV: outlay outside NPV()")
    b.ans(ws, "B14", "=NPV(B3,B7:B11)+B6", right, "Right NPV", 1e-6, "0.00")
    b.label(ws, "A15", "(c) XNPV with actual dates")
    b.ans(ws, "B15", "=XNPV(B3,B6:B11,C6:C11)", xn, "XNPV", 1e-6, "0.00")
    b.label(ws, "A16", "(d) Profitability index = PV of inflows / outlay")
    pi_ = profitability_index(rate, flows)
    b.ans(ws, "B16", "=NPV(B3,B7:B11)/-B6", pi_, "Profitability index", 1e-9, "0.000")
    b.label(ws, "A17", "Decision (NPV greater than 0?)")
    b.ans(ws, "B17", '=IF(B14>0,"ACCEPT","REJECT")', None)

    # ---- Ex2 IRR
    ws = b.sheet("Ex2_IRR", "Exercise 2 - IRR, XIRR, MIRR and payback (Rs crore)",
                 "Same project flows as Ex1 (B6:B11 here, dates in C). Fill IRR, XIRR, MIRR (finance rate 9%, reinvest rate 11%), "
                 "and build cumulative cash flow in D to find the payback period in years (interpolated).",
                 "IRR, XIRR, MIRR, cumulative cash flow, payback period")
    b.label(ws, "A3", "Finance rate", True)
    b.inp(ws, "B3", 0.09, "0.0%")
    b.label(ws, "A4", "Reinvestment rate", True)
    b.inp(ws, "B4", 0.11, "0.0%")
    b.hdr(ws, 5, 1, ["Year t", "Cash flow", "Date", "Cumulative CF", "Payback fraction"])
    for i, (f, d) in enumerate(zip(flows, dates)):
        r = 6 + i
        b.inp(ws, f"A{r}", i)
        b.inp(ws, f"B{r}", f)
        b.inp(ws, f"C{r}", d, "dd-mmm-yyyy")
    cum = 0
    cums = []
    for f in flows:
        cum += f
        cums.append(cum)
    for i in range(6):
        r = 6 + i
        b.ans(ws, f"D{r}", f"=B{r}" if i == 0 else f"=D{r - 1}+B{r}", cums[i], f"Cumulative t={i}", 1e-9, "0.0")
        if i == 0:
            b.ans(ws, f"E{r}", '=""', None)
        else:
            b.ans(ws, f"E{r}", f'=IF(AND(D{r - 1}<0,D{r}>=0),A{r - 1}+(-D{r - 1})/B{r},"")', None)
    irr_v = irr(flows)
    xirr_v = xirr(flows, [d.isoformat() for d in dates])
    mirr_v = mirr(flows, 0.09, 0.11)
    pb = payback(flows)
    assert abs(npv(irr_v, flows)) < 1e-8
    b.label(ws, "A13", "IRR")
    b.ans(ws, "B13", "=IRR(B6:B11)", irr_v, "IRR", 1e-6, "0.00%")
    b.label(ws, "A14", "XIRR (dates)")
    b.ans(ws, "B14", "=XIRR(B6:B11,C6:C11)", xirr_v, "XIRR", 1e-5, "0.00%")
    b.label(ws, "A15", "MIRR")
    b.ans(ws, "B15", "=MIRR(B6:B11,B3,B4)", mirr_v, "MIRR", 1e-6, "0.00%")
    b.label(ws, "A16", "Payback (years)")
    b.ans(ws, "B16", "=MIN(E7:E11)", pb, "Payback years", 1e-9, "0.00")
    b.label(ws, "A17", "NPV at the IRR (must be about 0)")
    b.ans(ws, "B17", "=B6+NPV(B13,B7:B11)", 0.0, "NPV at IRR is zero", 1e-6, "0.0000")

    # ---- Ex3 Loan
    P, r_a, yrs = 8000000, 0.095, 15
    n = yrs * 12
    i_m = r_a / 12
    sched = loan_schedule(P, i_m, n)
    emi_v = pmt(i_m, n, P)
    assert abs(sched[-1][4]) < 1e-4, "loan must amortise to zero"
    assert abs(emi_v - emi(i_m, n, P)) < 1e-9
    ws = b.sheet("Ex3_Loan", "Exercise 3 - Loan EMI and amortisation schedule (Rs)",
                 "Rs 80 lakh loan, 9.5 percent p.a., 15 years, monthly EMI. Fill EMI with PMT (make it positive), then build the schedule "
                 "from row 16: Opening, Interest = Opening x monthly rate, Principal = EMI - Interest, Closing. Then answer the questions in B9:B13.",
                 "PMT, IPMT, PPMT, building an amortisation schedule, closing balance check")
    b.label(ws, "A3", "Loan amount (Rs)", True)
    b.inp(ws, "B3", P, "#,##0")
    b.label(ws, "A4", "Annual rate", True)
    b.inp(ws, "B4", r_a, "0.00%")
    b.label(ws, "A5", "Years", True)
    b.inp(ws, "B5", yrs)
    b.label(ws, "A6", "Payments per year", True)
    b.inp(ws, "B6", 12)
    b.label(ws, "A7", "EMI (Rs per month)", True)
    b.ans(ws, "B7", "=PMT(B4/B6,B5*B6,-B3)", emi_v, "EMI", 1e-6, "#,##0.00")
    b.label(ws, "A9", "Month-1 interest via IPMT")
    b.ans(ws, "B9", "=-IPMT(B4/B6,1,B5*B6,B3)", sched[0][2], "Month-1 interest (IPMT)", 1e-5, "#,##0.00")
    b.label(ws, "A10", "Month-60 principal via PPMT")
    b.ans(ws, "B10", "=-PPMT(B4/B6,60,B5*B6,B3)", sched[59][3], "Month-60 principal (PPMT)", 1e-5, "#,##0.00")
    b.label(ws, "A11", "Balance after 60 payments (from schedule)")
    b.ans(ws, "B11", "=INDEX(E16:E195,60)", sched[59][4], "Balance after month 60", 1e-3, "#,##0.00")
    b.label(ws, "A12", "Total interest over the loan")
    b.ans(ws, "B12", "=SUM(C16:C195)", sum(x[2] for x in sched), "Total interest", 1e-2, "#,##0.00")
    b.label(ws, "A13", "Closing balance, month 180 (rounded, must be 0)")
    b.ans(ws, "B13", "=ROUND(E195,2)", 0.0, "Final balance is zero", 1e-6, "#,##0.00")
    b.hdr(ws, 15, 1, ["Month", "Opening", "Interest", "Principal", "Closing"])
    for k in range(1, n + 1):
        r = 15 + k
        b.inp(ws, f"A{r}", k)
        for col in "BCDE":
            ws[f"{col}{r}"].number_format = "#,##0.00"
            ws[f"{col}{r}"].font = BLACK
        if solved:
            ws[f"B{r}"] = "=$B$3" if k == 1 else f"=E{r - 1}"
            ws[f"C{r}"] = f"=B{r}*$B$4/$B$6"
            ws[f"D{r}"] = f"=$B$7-C{r}"
            ws[f"E{r}"] = f"=B{r}-D{r}"
        else:
            for col in "BCDE":
                ws[f"{col}{r}"].fill = ANS_FILL if k == 1 else PatternFill()
    b.checks.append(("Ex3_Loan", "Schedule closing month 60 (E75)", "E75", sched[59][4], 1e-3))
    b.checks.append(("Ex3_Loan", "Schedule interest month 180 (C195)", "C195", sched[-1][2], 1e-4))

    # ---- Ex4 FV/PV/RATE/NPER
    ws = b.sheet("Ex4_FV_PV", "Exercise 4 - FV, PV, RATE, NPER",
                 "Five small goal-planning questions. Remember the sign convention: money you pay out is negative, money you receive is positive, "
                 "and rate and nper must be per period. Fill the yellow cells.",
                 "FV, PV, RATE, NPER with sign convention; SIP; annuity due")
    qs = []
    b.hdr(ws, 3, 1, ["Item", "Input", "Value"])
    rows = [("Lump sum today (Rs lakh)", 10, None), ("Annual return", 0.08, "0.0%"), ("Years", 10, None),
            ("SIP per month (Rs)", 5000, "#,##0"), ("SIP annual return (nominal, monthly)", 0.12, "0.0%"),
            ("SIP years", 10, None), ("Target value (Rs lakh)", 25, None), ("Years to reach target", 8, None),
            ("Loan (Rs lakh)", 80, None), ("EMI you can afford (Rs lakh per month)", 0.9, "0.00"),
            ("Loan rate p.a.", 0.095, "0.0%")]
    for i, (lab, v, f) in enumerate(rows):
        r = 4 + i
        b.label(ws, f"A{r}", lab)
        b.inp(ws, f"B{r}", v, f)
    # B4 lump, B5 rate, B6 yrs, B7 sip, B8 sip rate, B9 sip yrs, B10 target, B11 yrs target, B12 loan, B13 emi, B14 loan rate
    ws["A16"] = "Question"
    ws["A16"].font = BOLD
    b.label(ws, "A17", "1. FV of the lump sum (Rs lakh)")
    b.ans(ws, "B17", "=FV(B5,B6,0,-B4)", fv(0.08, 10, pv=10), "FV lump sum", 1e-6, "0.0000")
    b.label(ws, "A18", "2. FV of the monthly SIP (Rs)")
    b.ans(ws, "B18", "=FV(B8/12,B9*12,-B7)", fv(0.01, 120, pmt=5000), "FV of SIP", 1e-4, "#,##0.00")
    b.label(ws, "A19", "3. Same SIP but paid at start of month (type 1)")
    b.ans(ws, "B19", "=FV(B8/12,B9*12,-B7,0,1)", fv(0.01, 120, pmt=5000, when=1), "FV SIP annuity due", 1e-4, "#,##0.00")
    b.label(ws, "A20", "4. Annual return needed for B4 to become B10 in B11 years")
    b.ans(ws, "B20", "=RATE(B11,0,-B4,B10)", cagr(10, 25, 8), "RATE", 1e-6, "0.00%")
    b.label(ws, "A21", "5. Months to repay the loan with the EMI in B13 (NPER)")
    nper_v = nper(0.095 / 12, 0.9, 80)
    b.ans(ws, "B21", "=NPER(B14/12,-B13,B12)", nper_v, "NPER months", 1e-6, "0.00")
    b.label(ws, "A22", "6. PV today of Rs 50,000 a month for 5 years at 10% p.a. (monthly)")
    b.ans(ws, "B22", "=PV(0.1/12,60,-50000)", annuity_pv(50000, 0.1 / 12, 60), "PV annuity", 1e-4, "#,##0.00")

    # ---- Ex5 Data table
    ws = b.sheet("Ex5_DataTable", "Exercise 5 - Sensitivity table (Data Table)",
                 "A project costs Rs 100 crore and earns Rs 30 crore in year 1, growing at g for 5 years. B9 is the NPV formula. "
                 "In Excel: select A12:E15 (corner A12 equals B9), Data > What-If Analysis > Data Table, Row input = B7 (growth), Column input = B6 (discount rate). "
                 "The yellow cells below carry direct formulas that give the identical grid (a script cannot create the TABLE() array), so you can check yours.",
                 "Two-way Data Table: NPV against discount rate and growth")
    b.label(ws, "A3", "Outlay (crore)", True)
    b.inp(ws, "B3", 100)
    b.label(ws, "A4", "Year-1 cash flow (crore)", True)
    b.inp(ws, "B4", 30)
    b.label(ws, "A5", "Years", True)
    b.inp(ws, "B5", 5)
    b.label(ws, "A6", "Discount rate", True)
    b.inp(ws, "B6", 0.12, "0.0%")
    b.label(ws, "A7", "Growth g", True)
    b.inp(ws, "B7", 0.03, "0.0%")

    def npv_g(c1, g, r, years, out):
        return -out + sum(c1 * (1 + g) ** (t - 1) / (1 + r) ** t for t in range(1, years + 1))
    base = npv_g(30, 0.03, 0.12, 5, 100)
    b.label(ws, "A9", "Base NPV (corner formula)", True)
    ws["B9"] = "=-B3+B4*(1-((1+B7)/(1+B6))^B5)/(B6-B7)"
    ws["B9"].font = BLACK
    ws["B9"].fill = ANS_FILL
    ws["B9"].number_format = "0.00"
    b.checks.append(("Ex5_DataTable", "Base NPV", "B9", base, 1e-6))
    gs = [0.0, 0.03, 0.06, 0.09]
    rs = [0.10, 0.12, 0.14, 0.16]
    ws["A12"] = "=B9"
    ws["A12"].number_format = "0.00"
    b.label(ws, "A11", "Rows = discount rate, columns = growth g")
    for j, g in enumerate(gs):
        b.inp(ws, f"{L(2 + j)}12", g, "0%")
    for i, r in enumerate(rs):
        b.inp(ws, f"A{13 + i}", r, "0%")
    b.label(ws, "A18", "Direct-formula grid (answer key for your Data Table)", True)
    for j, g in enumerate(gs):
        b.inp(ws, f"{L(2 + j)}19", g, "0%")
    for i, r in enumerate(rs):
        b.inp(ws, f"A{20 + i}", r, "0%")
        for j, g in enumerate(gs):
            col = L(2 + j)
            b.ans(ws, f"{col}{20 + i}", f"=-$B$3+$B$4*(1-((1+{col}$19)/(1+$A{20 + i}))^$B$5)/($A{20 + i}-{col}$19)",
                  npv_g(30, g, r, 5, 100), f"NPV r={r:.0%} g={g:.0%}", 1e-6, "0.00")
    # direct-formula grid also doubles as pre-filled data table in solved file: no TABLE() possible via openpyxl.

    # ---- Ex6 Goal seek
    ws = b.sheet("Ex6_GoalSeek", "Exercise 6 - Goal Seek",
                 "Part A: Sahyadri Foods sells 50,000 units with variable cost Rs 40 and fixed costs Rs 12,00,000. Find the selling price (B6) that makes profit (B8) zero: "
                 "Data > What-If Analysis > Goal Seek, Set cell B8, To value 0, By changing B6. "
                 "Part B: find the discount rate (B14) that makes the NPV (B16) zero for the flows in B12:B16... see layout. "
                 "In the solved file B6 and B14 hold the Goal Seek results (typed inputs, because Goal Seek overwrites a cell with a number).",
                 "Goal Seek for break-even price and for the rate that zeroes NPV")
    b.label(ws, "A3", "Units sold", True)
    b.inp(ws, "B3", 50000, "#,##0")
    b.label(ws, "A4", "Variable cost per unit (Rs)", True)
    b.inp(ws, "B4", 40)
    b.label(ws, "A5", "Fixed costs (Rs)", True)
    b.inp(ws, "B5", 1200000, "#,##0")
    b.label(ws, "A6", "Selling price (Rs) - changing cell", True)
    be_price = 40 + 1200000 / 50000
    b.inp(ws, "B6", be_price if solved else 50)
    b.label(ws, "A8", "Profit = units x (price - variable cost) - fixed", True)
    ws["B8"] = "=B3*(B6-B4)-B5"
    ws["B8"].font = BLACK
    ws["B8"].number_format = "#,##0.00"
    ws["B8"].fill = ANS_FILL
    b.checks.append(("Ex6_GoalSeek", "Profit at goal-seek price is 0 (solved) / starter shows -2,00,000 until you seek", "B8", 0.0, 1e-6))
    b.label(ws, "A9", "Analytic break-even price (check)")
    b.ans(ws, "B9", "=B4+B5/B3", be_price, "Analytic break-even price", 1e-9, "0.00")
    b.label(ws, "A11", "Part B: project flows (Rs crore), t=0 first", True)
    pf = [-90, 25, 35, 45, 30]
    for i, v in enumerate(pf):
        b.inp(ws, f"A{12 + i}", f"t={i}")
        b.inp(ws, f"B{12 + i}", v)
    b.label(ws, "A18", "Discount rate - changing cell", True)
    b.inp(ws, "B18", irr(pf) if solved else 0.05, "0.0000%")
    b.label(ws, "A19", "NPV at that rate - set cell", True)
    ws["B19"] = "=B12+NPV(B18,B13:B16)"
    ws["B19"].font = BLACK
    ws["B19"].fill = ANS_FILL
    ws["B19"].number_format = "0.0000"
    b.checks.append(("Ex6_GoalSeek", "NPV at goal-seek rate is 0", "B19", 0.0, 1e-6))
    b.label(ws, "A20", "IRR() as a check")
    b.ans(ws, "B20", "=IRR(B12:B16)", irr(pf), "IRR check", 1e-8, "0.0000%")
    return b, [
        ("Purpose", "Six guided exercises on the finance functions asked in analyst tests and interviews. Try each before peeking at the solved file."),
        ("Sign convention", "Cash you pay out is negative, cash you receive is positive. PMT, FV, PV, IPMT, PPMT flip sign relative to the loan amount."),
        ("How to use", "Starter: fill every yellow cell. Open the Checks sheet for PASS / FAIL against independent Python-computed values."),
        ("Units", "Ex1, Ex2, Ex5, Ex6B in Rs crore; Ex3 in Rs; Ex4 mixed as labelled."),
        ("Data Table note", "A script cannot create the TABLE() array. Ex5 carries a direct-formula grid with identical numbers to verify your own Data Table."),
    ]


# ======================================================================================================
# GUIDED DCF BUILD WORKBOOK
# ======================================================================================================
def build_dcf(solved):
    b = Book("m4-excel-guided-dcf-build", "M4 Guided Excel Build - DCF with Sensitivity", solved)

    # Company: Satpura Precision Ltd. (fictional Indian industrial precision-components firm, figures in Rs crore)
    yrs = ["FY26A", "FY27E", "FY28E", "FY29E", "FY30E", "FY31E"]
    base_rev = 1200.0
    g_rev = [0.14, 0.12, 0.10, 0.085, 0.07]
    ebitda_m = [0.21, 0.215, 0.22, 0.22, 0.22]
    da_pct = [0.045, 0.045, 0.045, 0.045, 0.045]
    capex_pct = [0.065, 0.060, 0.055, 0.050, 0.048]
    nwc_pct = [0.15, 0.15, 0.15, 0.15, 0.15, 0.15]
    tax_r = [0.25, 0.25, 0.25, 0.25, 0.25]

    wacc_val = 0.115
    g_term = 0.05
    exit_mult = 9.5
    mid_year = 1
    debt_val = 320.0
    cash_val = 110.0
    min_int = 15.0
    shares_cr = 8.0

    # ---- Python reference math
    revs = [base_rev]
    for g in g_rev:
        revs.append(revs[-1] * (1 + g))
    ebitdas = [revs[i + 1] * ebitda_m[i] for i in range(5)]
    das = [revs[i + 1] * da_pct[i] for i in range(5)]
    ebits = [ebitdas[i] - das[i] for i in range(5)]
    taxes = [ebits[i] * tax_r[i] for i in range(5)]
    nopats = [ebits[i] - taxes[i] for i in range(5)]
    capexs = [revs[i + 1] * capex_pct[i] for i in range(5)]
    nwcs = [revs[i] * nwc_pct[i] for i in range(6)]
    dnwcs = [nwcs[i + 1] - nwcs[i] for i in range(5)]
    fcffs = [nopats[i] + das[i] - capexs[i] - dnwcs[i] for i in range(5)]

    def dcf_calc(w, g_v, mult_v, my=mid_year):
        disc_p = [(i + 1) - 0.5 * my for i in range(5)]
        pv_fcffs = sum(fcffs[i] / (1 + w) ** disc_p[i] for i in range(5))
        tv_g = fcffs[-1] * (1 + g_v) / (w - g_v)
        tv_g_p = 4.5 if my == 1 else 5.0
        pv_tv_g = tv_g / (1 + w) ** tv_g_p
        ev_g = pv_fcffs + pv_tv_g
        eq_g = equity_from_ev(ev_g, debt_val, cash_val, min_int)
        px_g = eq_g / shares_cr

        tv_m = ebitdas[-1] * mult_v
        pv_tv_m = tv_m / (1 + w) ** 5.0
        ev_m = pv_fcffs + pv_tv_m
        eq_m = equity_from_ev(ev_m, debt_val, cash_val, min_int)
        px_m = eq_m / shares_cr
        return pv_fcffs, tv_g, pv_tv_g, ev_g, eq_g, px_g, tv_m, pv_tv_m, ev_m, eq_m, px_m

    pv_fcff_base, tv_g_b, pv_tv_g_b, ev_g_b, eq_g_b, px_g_b, tv_m_b, pv_tv_m_b, ev_m_b, eq_m_b, px_m_b = dcf_calc(
        wacc_val, g_term, exit_mult, mid_year
    )

    # ---- Sheet 1: Assumptions
    ws = b.sheet("Assumptions", "Assumptions - Satpura Precision Ltd. (Rs crore)",
                 "All hard-coded operating, valuation, and capital structure inputs sit here in blue font. "
                 "Do not edit blue inputs unless testing scenarios; link Forecast and DCF formulas back to this tab.",
                 "Operating drivers, WACC, terminal value inputs, mid-year toggle, and EV-to-Equity bridge items")
    b.hdr(ws, 3, 1, ["Driver / Assumption"] + yrs)
    b.label(ws, "A4", "Base Revenue (Rs cr)", True)
    b.inp(ws, "B4", base_rev, "#,##0.00")
    b.label(ws, "A5", "Revenue growth %")
    b.label(ws, "A6", "EBITDA margin %")
    b.label(ws, "A7", "D&A (% of revenue)")
    b.label(ws, "A8", "Capex (% of revenue)")
    b.label(ws, "A9", "NWC (% of revenue)")
    b.label(ws, "A10", "Effective tax rate")
    b.inp(ws, "B9", nwc_pct[0], "0.0%")
    for i in range(5):
        col = L(3 + i)
        b.inp(ws, f"{col}5", g_rev[i], "0.0%")
        b.inp(ws, f"{col}6", ebitda_m[i], "0.0%")
        b.inp(ws, f"{col}7", da_pct[i], "0.0%")
        b.inp(ws, f"{col}8", capex_pct[i], "0.0%")
        b.inp(ws, f"{col}9", nwc_pct[i + 1], "0.0%")
        b.inp(ws, f"{col}10", tax_r[i], "0.0%")

    b.hdr(ws, 13, 1, ["Valuation & Bridge Inputs", "Value"])
    val_rows = [
        ("WACC", wacc_val, "0.0%"),
        ("Terminal growth rate (g)", g_term, "0.0%"),
        ("Exit EV/EBITDA multiple (x)", exit_mult, "0.0"),
        ("Mid-year convention (1=Yes, 0=No)", mid_year, "0"),
        ("Total Debt (Rs cr)", debt_val, "#,##0.00"),
        ("Cash & Equivalents (Rs cr)", cash_val, "#,##0.00"),
        ("Minority Interest (Rs cr)", min_int, "#,##0.00"),
        ("Diluted Shares (crore)", shares_cr, "0.00"),
    ]
    for idx, (lab, val, fmt) in enumerate(val_rows):
        r = 14 + idx
        b.label(ws, f"A{r}", lab, idx in (0, 1, 2, 3))
        b.inp(ws, f"B{r}", val, fmt)

    # ---- Sheet 2: Forecast
    ws = b.sheet("Forecast", "Operating Forecast (FY26A - FY31E, Rs crore)",
                 "Build driver-based formulas linking to Assumptions. Yellow cells are checked against Python reference values. "
                 "Revenue in B5 links to Assumptions!B4; NWC in B13 sets the FY26A base for Year 1 Delta NWC.",
                 "5-year Revenue, EBITDA, D&A, EBIT, NOPAT, Capex, NWC, and Change in NWC schedules")
    b.hdr(ws, 4, 1, ["Line Item (Rs cr)"] + yrs)
    for r, lab, is_b in [(5, "Revenue", True), (6, "EBITDA", True), (7, "Less: D&A", False),
                         (8, "EBIT", True), (9, "Less: Taxes on EBIT", False), (10, "NOPAT", True),
                         (12, "Capex", False), (13, "Net Working Capital (NWC)", False), (14, "Change in NWC (Delta NWC)", True)]:
        b.label(ws, f"A{r}", lab, is_b)
    b.ans(ws, "B5", "=Assumptions!B4", revs[0], "FY26A Revenue", 1e-4, "#,##0.00", link=True)
    b.ans(ws, "B13", "=B5*Assumptions!B9", nwcs[0], "FY26A NWC", 1e-4, "#,##0.00")
    for i in range(5):
        col = L(3 + i)
        prev = L(2 + i)
        yr_lbl = yrs[i + 1]
        b.ans(ws, f"{col}5", f"={prev}5*(1+Assumptions!{col}5)", revs[i + 1], f"{yr_lbl} Revenue", 1e-4, "#,##0.00")
        b.ans(ws, f"{col}6", f"={col}5*Assumptions!{col}6", ebitdas[i], f"{yr_lbl} EBITDA", 1e-4, "#,##0.00")
        b.ans(ws, f"{col}7", f"={col}5*Assumptions!{col}7", das[i], f"{yr_lbl} D&A", 1e-4, "#,##0.00")
        b.ans(ws, f"{col}8", f"={col}6-{col}7", ebits[i], f"{yr_lbl} EBIT", 1e-4, "#,##0.00")
        b.ans(ws, f"{col}9", f"={col}8*Assumptions!{col}10", taxes[i], f"{yr_lbl} Taxes", 1e-4, "#,##0.00")
        b.ans(ws, f"{col}10", f"={col}8-{col}9", nopats[i], f"{yr_lbl} NOPAT", 1e-4, "#,##0.00")
        b.ans(ws, f"{col}12", f"={col}5*Assumptions!{col}8", capexs[i], f"{yr_lbl} Capex", 1e-4, "#,##0.00")
        b.ans(ws, f"{col}13", f"={col}5*Assumptions!{col}9", nwcs[i + 1], f"{yr_lbl} NWC", 1e-4, "#,##0.00")
        b.ans(ws, f"{col}14", f"={col}13-{prev}13", dnwcs[i], f"{yr_lbl} Delta NWC", 1e-4, "#,##0.00")

    # ---- Sheet 3: DCF
    ws = b.sheet("DCF", "DCF Valuation & EV-to-Equity Bridge (Rs crore)",
                 "Pull NOPAT, D&A, Capex, and Delta NWC from Forecast, compute FCFF, apply the mid-year discount toggle, "
                 "calculate Terminal Value via both Gordon Growth and Exit Multiple, and bridge EV to Implied Share Price.",
                 "FCFF schedule, mid-year discount factors, Gordon & Exit Multiple TV, EV-to-Equity bridge")
    b.hdr(ws, 4, 1, ["DCF Component (Rs cr)", "FY27E (t=1)", "FY28E (t=2)", "FY29E (t=3)", "FY30E (t=4)", "FY31E (t=5)"])
    for r, lab, is_b in [(5, "Period (t)", False), (6, "NOPAT", False), (7, "(+) D&A", False),
                         (8, "(-) Capex", False), (9, "(-) Change in NWC", False), (10, "Unlevered FCF (FCFF)", True),
                         (11, "Discount Period (years)", False), (12, "Discount Factor", False), (13, "PV of FCFF", True)]:
        b.label(ws, f"A{r}", lab, is_b)
    for i in range(5):
        col = L(2 + i)
        fcol = L(3 + i)
        yr_lbl = yrs[i + 1]
        b.inp(ws, f"{col}5", i + 1, "0")
        b.ans(ws, f"{col}6", f"=Forecast!{fcol}10", nopats[i], None, 1e-4, "#,##0.00", link=True)
        b.ans(ws, f"{col}7", f"=Forecast!{fcol}7", das[i], None, 1e-4, "#,##0.00", link=True)
        b.ans(ws, f"{col}8", f"=Forecast!{fcol}12", capexs[i], None, 1e-4, "#,##0.00", link=True)
        b.ans(ws, f"{col}9", f"=Forecast!{fcol}14", dnwcs[i], None, 1e-4, "#,##0.00", link=True)
        b.ans(ws, f"{col}10", f"={col}6+{col}7-{col}8-{col}9", fcffs[i], f"{yr_lbl} FCFF", 1e-4, "#,##0.00")
        dp = (i + 1) - 0.5 * mid_year
        df = 1.0 / (1 + wacc_val) ** dp
        b.ans(ws, f"{col}11", f"={col}5-0.5*Assumptions!$B$17", dp, None, 1e-6, "0.0")
        b.ans(ws, f"{col}12", f"=1/(1+Assumptions!$B$14)^{col}11", df, None, 1e-6, "0.0000")
        b.ans(ws, f"{col}13", f"={col}10*{col}12", fcffs[i] * df, f"{yr_lbl} PV of FCFF", 1e-4, "#,##0.00")

    b.hdr(ws, 16, 1, ["Valuation Summary (Rs cr)", "Gordon Growth", "Exit Multiple"])
    sum_labels = [
        (17, "PV of Explicit FCFFs (FY27E-FY31E)", True),
        (18, "Terminal Value (at Year 5)", False),
        (19, "TV Discount Period (years)", False),
        (20, "PV of Terminal Value", False),
        (21, "Enterprise Value (EV)", True),
        (22, "TV as % of EV", False),
        (23, "Implied Exit EV/EBITDA (x)", False),
        (24, "Less: Total Debt", False),
        (25, "Plus: Cash & Equivalents", False),
        (26, "Less: Minority Interest", False),
        (27, "Implied Equity Value", True),
        (28, "Diluted Shares (crore)", False),
        (29, "Implied Share Price (Rs)", True),
        (31, "Sanity check: WACC > g (1=OK)", True),
    ]
    for r, lab, is_b in sum_labels:
        b.label(ws, f"A{r}", lab, is_b)

    b.ans(ws, "B17", "=SUM(B13:F13)", pv_fcff_base, "PV of Explicit FCFFs", 1e-3, "#,##0.00")
    b.ans(ws, "C17", "=B17", pv_fcff_base, None, 1e-3, "#,##0.00")
    b.ans(ws, "B18", "=F10*(1+Assumptions!$B$15)/(Assumptions!$B$14-Assumptions!$B$15)", tv_g_b, "Gordon Terminal Value", 1e-2, "#,##0.00")
    b.ans(ws, "C18", "=Forecast!G6*Assumptions!$B$16", tv_m_b, "Exit Multiple Terminal Value", 1e-2, "#,##0.00")
    b.ans(ws, "B19", "=IF(Assumptions!$B$17=1,4.5,5)", 4.5, None, 1e-6, "0.0")
    b.ans(ws, "C19", "=5", 5.0, None, 1e-6, "0.0")
    b.ans(ws, "B20", "=B18/(1+Assumptions!$B$14)^B19", pv_tv_g_b, "PV of Gordon TV", 1e-2, "#,##0.00")
    b.ans(ws, "C20", "=C18/(1+Assumptions!$B$14)^C19", pv_tv_m_b, "PV of Exit Multiple TV", 1e-2, "#,##0.00")
    b.ans(ws, "B21", "=B17+B20", ev_g_b, "Enterprise Value (Gordon)", 1e-2, "#,##0.00")
    b.ans(ws, "C21", "=C17+C20", ev_m_b, "Enterprise Value (Exit)", 1e-2, "#,##0.00")
    b.ans(ws, "B22", "=B20/B21", pv_tv_g_b / ev_g_b, "TV % of EV (Gordon)", 1e-4, "0.0%")
    b.ans(ws, "C22", "=C20/C21", pv_tv_m_b / ev_m_b, "TV % of EV (Exit)", 1e-4, "0.0%")
    b.ans(ws, "B23", "=B18/Forecast!G6", tv_g_b / ebitdas[-1], "Implied Exit EV/EBITDA (Gordon)", 1e-3, "0.00")
    b.ans(ws, "C23", "=C18/Forecast!G6", tv_m_b / ebitdas[-1], None, 1e-3, "0.00")
    b.ans(ws, "B24", "=Assumptions!$B$18", debt_val, None, 1e-4, "#,##0.00", link=True)
    b.ans(ws, "C24", "=B24", debt_val, None, 1e-4, "#,##0.00")
    b.ans(ws, "B25", "=Assumptions!$B$19", cash_val, None, 1e-4, "#,##0.00", link=True)
    b.ans(ws, "C25", "=B25", cash_val, None, 1e-4, "#,##0.00")
    b.ans(ws, "B26", "=Assumptions!$B$20", min_int, None, 1e-4, "#,##0.00", link=True)
    b.ans(ws, "C26", "=B26", min_int, None, 1e-4, "#,##0.00")
    b.ans(ws, "B27", "=B21-B24+B25-B26", eq_g_b, "Equity Value (Gordon)", 1e-2, "#,##0.00")
    b.ans(ws, "C27", "=C21-C24+C25-C26", eq_m_b, "Equity Value (Exit)", 1e-2, "#,##0.00")
    b.ans(ws, "B28", "=Assumptions!$B$21", shares_cr, None, 1e-4, "0.00", link=True)
    b.ans(ws, "C28", "=B28", shares_cr, None, 1e-4, "0.00")
    b.ans(ws, "B29", "=B27/B28", px_g_b, "Implied Share Price (Gordon)", 1e-2, "#,##0.00")
    b.ans(ws, "C29", "=C27/C28", px_m_b, "Implied Share Price (Exit)", 1e-2, "#,##0.00")
    b.ans(ws, "B31", "=IF(Assumptions!$B$14>Assumptions!$B$15,1,0)", 1, "Sanity WACC > g", 1e-6, "0")

    # ---- Sheet 4: Output_Sensitivity
    ws = b.sheet("Output_Sensitivity", "Output Summary & Two-Way Sensitivity (Rs per share)",
                 "Summary share price outputs and two-way sensitivity grids for Implied Share Price (Rs). "
                 "Note: openpyxl cannot write Excel TABLE() arrays, so the grids use direct formula equivalents that match Excel Data Tables.",
                 "Blended share price output, WACC vs g grid, WACC vs Exit Multiple grid, and tie-out check")
    b.hdr(ws, 4, 1, ["Valuation Summary", "Implied Share Price (Rs)"])
    b.label(ws, "A5", "Gordon Growth (Perpetuity)", True)
    b.ans(ws, "B5", "=DCF!B29", px_g_b, "Output Gordon Price", 1e-2, "#,##0.00", link=True)
    b.label(ws, "A6", "Exit EV/EBITDA Multiple", True)
    b.ans(ws, "B6", "=DCF!C29", px_m_b, "Output Exit Price", 1e-2, "#,##0.00", link=True)
    b.label(ws, "A7", "Blended Average (50/50)", True)
    b.ans(ws, "B7", "=AVERAGE(B5,B6)", (px_g_b + px_m_b) / 2, "Blended Share Price", 1e-2, "#,##0.00")
    b.label(ws, "A8", "Tie-out check vs grid centers (0 = OK)", True)
    b.ans(ws, "B8", "=ABS(B5-D14)+ABS(B6-D23)", 0.0, "Sensitivity Tie-out", 1e-4, "0.0000")

    waccs = [0.095, 0.105, 0.115, 0.125, 0.135]
    gs = [0.03, 0.04, 0.05, 0.06, 0.07]
    mults = [7.5, 8.5, 9.5, 10.5, 11.5]

    b.label(ws, "A10", "Table 1: Implied Share Price (Rs) - WACC (rows) vs Terminal Growth g (cols)", True)
    b.hdr(ws, 11, 1, ["WACC \\ g"] + [f"{g:.1%}" for g in gs])
    for j, g_v in enumerate(gs):
        b.inp(ws, f"{L(2 + j)}11", g_v, "0.0%")
    for i, w_v in enumerate(waccs):
        r = 12 + i
        b.inp(ws, f"A{r}", w_v, "0.0%")
        for j, g_v in enumerate(gs):
            col = L(2 + j)
            w_ref = f"$A{r}"
            g_ref = f"{col}$11"
            t_ref = "Assumptions!$B$17"
            pv_expr = (
                f"(DCF!$B$10/(1+{w_ref})^(1-0.5*{t_ref})"
                f"+DCF!$C$10/(1+{w_ref})^(2-0.5*{t_ref})"
                f"+DCF!$D$10/(1+{w_ref})^(3-0.5*{t_ref})"
                f"+DCF!$E$10/(1+{w_ref})^(4-0.5*{t_ref})"
                f"+DCF!$F$10/(1+{w_ref})^(5-0.5*{t_ref})"
                f"+(DCF!$F$10*(1+{g_ref})/({w_ref}-{g_ref}))/(1+{w_ref})^IF({t_ref}=1,4.5,5)"
                f"-DCF!$B$24+DCF!$B$25-DCF!$B$26)/DCF!$B$28"
            )
            _, _, _, _, _, px_ij, _, _, _, _, _ = dcf_calc(w_v, g_v, exit_mult, mid_year)
            lbl = f"Sens Gordon WACC={w_v:.1%} g={g_v:.1%}" if (i, j) in ((0, 0), (2, 2), (4, 4)) else None
            b.ans(ws, f"{col}{r}", f"={pv_expr}", px_ij, lbl, 1e-2, "#,##0.00")

    b.label(ws, "A19", "Table 2: Implied Share Price (Rs) - WACC (rows) vs Exit EV/EBITDA Multiple (cols)", True)
    b.hdr(ws, 20, 1, ["WACC \\ Exit x"] + [f"{m:.1f}x" for m in mults])
    for j, m_v in enumerate(mults):
        b.inp(ws, f"{L(2 + j)}20", m_v, "0.0")
    for i, w_v in enumerate(waccs):
        r = 21 + i
        b.inp(ws, f"A{r}", w_v, "0.0%")
        for j, m_v in enumerate(mults):
            col = L(2 + j)
            w_ref = f"$A{r}"
            m_ref = f"{col}$20"
            t_ref = "Assumptions!$B$17"
            pv_expr = (
                f"(DCF!$B$10/(1+{w_ref})^(1-0.5*{t_ref})"
                f"+DCF!$C$10/(1+{w_ref})^(2-0.5*{t_ref})"
                f"+DCF!$D$10/(1+{w_ref})^(3-0.5*{t_ref})"
                f"+DCF!$E$10/(1+{w_ref})^(4-0.5*{t_ref})"
                f"+DCF!$F$10/(1+{w_ref})^(5-0.5*{t_ref})"
                f"+(Forecast!$G$6*{m_ref})/(1+{w_ref})^5"
                f"-DCF!$B$24+DCF!$B$25-DCF!$B$26)/DCF!$B$28"
            )
            _, _, _, _, _, _, _, _, _, _, px_ij = dcf_calc(w_v, g_term, m_v, mid_year)
            lbl = f"Sens Exit WACC={w_v:.1%} mult={m_v:.1f}x" if (i, j) in ((0, 0), (2, 2), (4, 4)) else None
            b.ans(ws, f"{col}{r}", f"={pv_expr}", px_ij, lbl, 1e-2, "#,##0.00")

    return b, [
        ("Purpose", "Guided 5-year unlevered DCF build for Satpura Precision Ltd. (fictional, Rs crore) with mid-year toggle, dual Terminal Value methods, and two-way sensitivity."),
        ("How to use", "Starter: fill every yellow cell using formulas referencing Assumptions and Forecast. Open the Checks tab to verify PASS against independent Python values."),
        ("Mid-year convention", "Toggle = 1 discounts explicit FCFFs at t - 0.5 and Gordon TV at 4.5 years (since perpetuity flows arrive mid-year); Exit Multiple TV stays at 5.0 years."),
        ("Sensitivity note", "Excel Data Tables use TABLE() arrays that openpyxl cannot write. Output_Sensitivity uses direct formula equivalents that match Excel Data Tables cell-for-cell."),
        ("Units", "All rupee figures in Rs crore except Implied Share Price (Rs per share). Diluted shares in crore."),
    ]


# ======================================================================================================
def recalc_and_verify(path):
    """Round-trip through LibreOffice to recalculate, then require every Checks row to read PASS."""
    if not shutil.which("soffice"):
        print("  (LibreOffice not found; skipped recalculation check)")
        return
    tmp = tempfile.mkdtemp()
    subprocess.run(["soffice", "--headless", "--convert-to", "xlsx", "--outdir", tmp, path],
                   check=True, capture_output=True, timeout=180)
    wb = openpyxl.load_workbook(os.path.join(tmp, os.path.basename(path)), data_only=True)
    ck = wb["Checks"]
    bad = []
    n = 0
    for row in ck.iter_rows(min_row=4, values_only=True):
        if row[0] and row[5] is not None and row[1]:
            n += 1
            if row[5] != "PASS":
                bad.append(row)
    shutil.rmtree(tmp, ignore_errors=True)
    assert not bad, f"{os.path.basename(path)}: failing checks after recalculation: {bad[:5]}"
    print(f"  recalculated in LibreOffice: {n} checks all PASS")


def main():
    for builder in (build_core, build_fin, build_dcf):
        for solved in (False, True):
            b, instr = builder(solved)
            b.finish(instr)
            path = b.save()
            wb = openpyxl.load_workbook(path)  # must re-open cleanly
            nform = sum(1 for ws in wb for row in ws.iter_rows() for c in row if isinstance(c.value, str) and c.value.startswith("="))
            print(f"{os.path.basename(path)}: sheets={wb.sheetnames} checks={b.n_checks} formulas={nform}")
            if solved:
                assert nform > 40, "solved workbook must contain live formulas"
                recalc_and_verify(path)


if __name__ == "__main__":
    main()
