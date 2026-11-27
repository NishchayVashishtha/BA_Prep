"""Generate the guided-exercise workbooks for M4 (fictional data, live formulas in the solved files).

Run: .venv/bin/python scripts/gen_excel.py
Writes public/downloads/m4-excel-core-functions-{starter,solved}.xlsx and
        public/downloads/m4-excel-finance-functions-{starter,solved}.xlsx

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
    for builder in (build_core, build_fin):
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
