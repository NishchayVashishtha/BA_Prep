"""
Generate starter and solved workbooks for m4-excel-three-statement-build
"""
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
import os

os.makedirs('public/downloads', exist_ok=True)

HDR_FILL = PatternFill(start_color="1F497D", end_color="1F497D", fill_type="solid")
SUB_FILL = PatternFill(start_color="DCE6F1", end_color="DCE6F1", fill_type="solid")
BLUE_FONT = Font(name="Calibri", size=11, color="0000FF")
BLACK_FONT = Font(name="Calibri", size=11, color="000000")
GREEN_FONT = Font(name="Calibri", size=11, color="008000")
BOLD_BLACK = Font(name="Calibri", size=11, bold=True, color="000000")
WHITE_BOLD = Font(name="Calibri", size=11, bold=True, color="FFFFFF")
TITLE_FONT = Font(name="Calibri", size=14, bold=True, color="1F497D")
YELLOW_FILL = PatternFill(start_color="FFF2CC", end_color="FFF2CC", fill_type="solid")
GREEN_CHECK = PatternFill(start_color="E2EFDA", end_color="E2EFDA", fill_type="solid")

THIN_BORDER = Border(
    left=Side(style='thin', color='D9D9D9'),
    right=Side(style='thin', color='D9D9D9'),
    top=Side(style='thin', color='D9D9D9'),
    bottom=Side(style='thin', color='D9D9D9')
)
TOP_THIN_BOTTOM_DOUBLE = Border(
    top=Side(style='thin', color='000000'),
    bottom=Side(style='double', color='000000')
)

def create_workbooks():
    for mode in ['starter', 'solved']:
        wb = openpyxl.Workbook()
        # Sheet 1: Cover & Instructions
        ws_cover = wb.active
        ws_cover.title = "Instructions"
        ws_cover.views.sheetView[0].showGridLines = True
        
        ws_cover['B2'] = "PREFERRED SQUARE ANALYST TRAINING: THREE-STATEMENT MODEL"
        ws_cover['B2'].font = TITLE_FONT
        ws_cover['B4'] = "Objective: Build a fully integrated 3-year projection model for Apex Consumer Goods Ltd (₹ Crore)."
        ws_cover['B4'].font = BOLD_BLACK
        
        instructions = [
            ("1. Assumptions", "Review operating assumptions on the 'Model' tab (all blue input cells)."),
            ("2. Operating Schedules", "Complete Working Capital (AR, Inv, AP) and PP&E roll-forward schedules."),
            ("3. Debt Schedule", "Model Term Loan repayment and interest expense (interest on average balance toggle)."),
            ("4. Financial Statements", "Link Income Statement -> Cash Flow Statement -> Balance Sheet."),
            ("5. Cash Sweep & Tie-Out", "Ending cash on CFS must drive BS Cash. Net Income flows to Retained Earnings."),
            ("6. Master Check", "Row 82 checks: Total Assets - (Total Debt + Other Liab + Equity) == 0 (tolerance < 0.01).")
        ]
        
        for idx, (title, desc) in enumerate(instructions, start=6):
            ws_cover.cell(row=idx, column=2, value=title).font = BOLD_BLACK
            ws_cover.cell(row=idx, column=3, value=desc).font = BLACK_FONT
            
        ws_cover.column_dimensions['B'].width = 28
        ws_cover.column_dimensions['C'].width = 80
        
        # Sheet 2: Model (Integrated 3-Statement + Schedules)
        ws = wb.create_sheet(title="Model")
        ws.views.sheetView[0].showGridLines = True
        
        ws['B2'] = "Apex Consumer Products Ltd — 3-Statement Financial Model (₹ Cr)"
        ws['B2'].font = TITLE_FONT
        
        headers = ["Line Item / Schedule", "Ref / Unit", "FY24A", "FY25E", "FY26E", "FY27E"]
        for col_idx, h in enumerate(headers, start=2):
            cell = ws.cell(row=4, column=col_idx, value=h)
            cell.fill = HDR_FILL
            cell.font = WHITE_BOLD
            cell.alignment = Alignment(horizontal="center" if col_idx > 2 else "left")
            
        # Section 1: Operating Assumptions
        ws.cell(row=5, column=2, value="1. Operating Assumptions").font = BOLD_BLACK
        ws.merge_cells('B5:G5')
        ws.cell(row=5, column=2).fill = SUB_FILL
        
        assumptions = [
            (6, "Revenue Growth Rate (%)", "%", None, 0.15, 0.14, 0.12),
            (7, "COGS (% of Revenue)", "%", 0.55, 0.54, 0.53, 0.52),
            (8, "SG&A (% of Revenue)", "%", 0.18, 0.175, 0.17, 0.165),
            (9, "Effective Tax Rate (%)", "%", 0.25, 0.25, 0.25, 0.25),
            (10, "DSO (Days Sales Outstanding)", "Days", 45, 45, 42, 40),
            (11, "DIO (Days Inventory Outstanding)", "Days", 60, 60, 58, 55),
            (12, "DPO (Days Payable Outstanding)", "Days", 50, 50, 48, 48),
            (13, "Capex (% of Revenue)", "%", 0.06, 0.06, 0.055, 0.05),
            (14, "Depreciation Rate (% of Beg PP&E)", "%", 0.10, 0.10, 0.10, 0.10),
            (15, "Term Loan Interest Rate (%)", "%", 0.09, 0.09, 0.09, 0.09),
            (16, "Cash Interest Earned Rate (%)", "%", 0.05, 0.05, 0.05, 0.05),
            (17, "Dividend Payout Ratio (%)", "%", 0.20, 0.20, 0.20, 0.20),
            (18, "Average Balance Interest Toggle (1=Avg, 0=Beg)", "Toggle", 1, 1, 1, 1),
        ]
        
        for r, name, unit, y0, y1, y2, y3 in assumptions:
            ws.cell(row=r, column=2, value=name).font = BLACK_FONT
            ws.cell(row=r, column=3, value=unit).font = BLACK_FONT
            ws.cell(row=r, column=4, value=y0).font = BLUE_FONT
            ws.cell(row=r, column=5, value=y1).font = BLUE_FONT
            ws.cell(row=r, column=6, value=y2).font = BLUE_FONT
            ws.cell(row=r, column=7, value=y3).font = BLUE_FONT
            for col in range(4, 8):
                if unit == "%":
                    ws.cell(row=r, column=col).number_format = '0.0%'
                elif unit == "Days":
                    ws.cell(row=r, column=col).number_format = '0'

        # Section 2: Income Statement
        ws.cell(row=20, column=2, value="2. Income Statement (₹ Cr)").font = BOLD_BLACK
        ws.merge_cells('B20:G20')
        ws.cell(row=20, column=2).fill = SUB_FILL
        
        ws.cell(row=21, column=2, value="Revenue").font = BOLD_BLACK
        ws.cell(row=21, column=4, value=500.0).font = BLUE_FONT # FY24A
        
        ws.cell(row=22, column=2, value="Cost of Goods Sold (COGS)").font = BLACK_FONT
        ws.cell(row=22, column=4, value=275.0).font = BLUE_FONT
        
        ws.cell(row=23, column=2, value="Gross Profit").font = BOLD_BLACK
        ws.cell(row=23, column=4, value=225.0).font = BLACK_FONT
        
        ws.cell(row=24, column=2, value="SG&A Expenses").font = BLACK_FONT
        ws.cell(row=24, column=4, value=90.0).font = BLUE_FONT
        
        ws.cell(row=25, column=2, value="EBITDA").font = BOLD_BLACK
        ws.cell(row=25, column=4, value=135.0).font = BLACK_FONT
        
        ws.cell(row=26, column=2, value="Depreciation & Amortisation").font = BLACK_FONT
        ws.cell(row=26, column=4, value=20.0).font = BLUE_FONT
        
        ws.cell(row=27, column=2, value="Operating Profit (EBIT)").font = BOLD_BLACK
        ws.cell(row=27, column=4, value=115.0).font = BLACK_FONT
        
        ws.cell(row=28, column=2, value="Interest Expense (Term Loan)").font = BLACK_FONT
        ws.cell(row=28, column=4, value=9.0).font = BLUE_FONT
        
        ws.cell(row=29, column=2, value="Interest Income (Cash Balance)").font = BLACK_FONT
        ws.cell(row=29, column=4, value=2.0).font = BLUE_FONT
        
        ws.cell(row=30, column=2, value="Profit Before Tax (PBT)").font = BOLD_BLACK
        ws.cell(row=30, column=4, value=108.0).font = BLACK_FONT
        
        ws.cell(row=31, column=2, value="Tax Expense").font = BLACK_FONT
        ws.cell(row=31, column=4, value=27.0).font = BLUE_FONT
        
        ws.cell(row=32, column=2, value="Net Income").font = BOLD_BLACK
        ws.cell(row=32, column=4, value=81.0).font = BLACK_FONT
        
        # Section 3: Balance Sheet
        ws.cell(row=34, column=2, value="3. Balance Sheet (₹ Cr)").font = BOLD_BLACK
        ws.merge_cells('B34:G34')
        ws.cell(row=34, column=2).fill = SUB_FILL
        
        bs_items = [
            (35, "Cash & Equivalents", 40.0),
            (36, "Accounts Receivable (Trade Receivables)", 61.64), # 500 * 45/365
            (37, "Inventories", 45.21), # 275 * 60/365
            (38, "Total Current Assets", 146.85),
            (39, "Gross PP&E", 250.0),
            (40, "Less: Accumulated Depreciation", -50.0),
            (41, "Net PP&E", 200.0),
            (42, "Total Assets", 346.85),
            (43, "Accounts Payable (Trade Payables)", 37.67), # 275 * 50/365
            (44, "Total Current Liabilities", 37.67),
            (45, "Term Loan (Long-Term Debt)", 100.0),
            (46, "Total Liabilities", 137.67),
            (47, "Share Capital", 100.0),
            (48, "Retained Earnings", 109.18),
            (49, "Total Equity", 209.18),
            (50, "Total Liabilities & Equity", 346.85),
            (51, "Balance Sheet Check (Assets - Liab - Equity)", 0.0)
        ]
        for r, name, fy24 in bs_items:
            ws.cell(row=r, column=2, value=name).font = BOLD_BLACK if "Total" in name or "Check" in name or "Net PP" in name else BLACK_FONT
            ws.cell(row=r, column=4, value=fy24).font = BLUE_FONT if r in [35, 39, 40, 45, 47, 48] else BLACK_FONT

        # Section 4: Cash Flow Statement
        ws.cell(row=53, column=2, value="4. Cash Flow Statement (₹ Cr)").font = BOLD_BLACK
        ws.merge_cells('B53:G53')
        ws.cell(row=53, column=2).fill = SUB_FILL
        
        cfs_items = [
            (54, "Cash Flow from Operations (CFO):"),
            (55, "  Net Income"),
            (56, "  Plus: Depreciation & Amortisation"),
            (57, "  Less: Change in Accounts Receivable"),
            (58, "  Less: Change in Inventory"),
            (59, "  Plus: Change in Accounts Payable"),
            (60, "Cash Generated from Operations (CFO)"),
            (61, "Cash Flow from Investing (CFI):"),
            (62, "  Capital Expenditures (Capex)"),
            (63, "Cash Flow from Financing (CFF):"),
            (64, "  Repayment of Term Loan"),
            (65, "  Dividends Paid"),
            (66, "Net Change in Cash"),
            (67, "Beginning Cash Balance"),
            (68, "Ending Cash Balance")
        ]
        for r, name in cfs_items:
            ws.cell(row=r, column=2, value=name).font = BOLD_BLACK if "Cash Flow from" in name or "CFO)" in name or "Ending" in name else BLACK_FONT
            
        # Section 5: Supporting Schedules
        ws.cell(row=70, column=2, value="5. Supporting Schedules (Working Capital, PP&E, Debt) (₹ Cr)").font = BOLD_BLACK
        ws.merge_cells('B70:G70')
        ws.cell(row=70, column=2).fill = SUB_FILL
        
        schedules = [
            (71, "PP&E Corkscrew: Beginning Balance"),
            (72, "  Plus: Capital Expenditures"),
            (73, "  Less: Depreciation Expense"),
            (74, "PP&E Corkscrew: Ending Net Balance"),
            (75, "Debt Corkscrew: Beginning Term Loan"),
            (76, "  Less: Principal Repayment (Scheduled)"),
            (77, "Debt Corkscrew: Ending Term Loan"),
            (78, "Average Term Loan Balance"),
            (79, "Working Capital: Accounts Receivable (DSO)"),
            (80, "Working Capital: Inventory (DIO)"),
            (81, "Working Capital: Accounts Payable (DPO)"),
            (82, "Non-Cash Working Capital (AR + Inv - AP)"),
            (83, "Change in Working Capital (ΔNWC)")
        ]
        for r, name in schedules:
            ws.cell(row=r, column=2, value=name).font = BOLD_BLACK if "Ending" in name or "Non-Cash" in name else BLACK_FONT

        # If solved, populate formulas for columns E, F, G (FY25E, FY26E, FY27E)
        section_headers = [20, 34, 53, 70]
        if mode == 'solved':
            for col_letter, prev_letter in [('E', 'D'), ('F', 'E'), ('G', 'F')]:
                # Income statement
                ws[f'{col_letter}21'] = f"={prev_letter}21*(1+{col_letter}6)" # Rev = PrevRev * (1 + Growth)
                ws[f'{col_letter}22'] = f"={col_letter}21*{col_letter}7" # COGS = Rev * COGS%
                ws[f'{col_letter}23'] = f"={col_letter}21-{col_letter}22" # Gross Profit = Rev - COGS
                ws[f'{col_letter}24'] = f"={col_letter}21*{col_letter}8" # SG&A = Rev * SG&A%
                ws[f'{col_letter}25'] = f"={col_letter}23-{col_letter}24" # EBITDA = GP - SG&A
                ws[f'{col_letter}26'] = f"={col_letter}73" # D&A from PP&E schedule
                ws[f'{col_letter}27'] = f"={col_letter}25-{col_letter}26" # EBIT = EBITDA - D&A
                ws[f'{col_letter}28'] = f"=IF({col_letter}18=1, {col_letter}78*{col_letter}15, {prev_letter}45*{col_letter}15)" # Interest Expense
                ws[f'{col_letter}29'] = f"={prev_letter}35*{col_letter}16" # Interest Income
                ws[f'{col_letter}30'] = f"={col_letter}27-{col_letter}28+{col_letter}29" # PBT
                ws[f'{col_letter}31'] = f"=MAX(0, {col_letter}30*{col_letter}9)" # Tax
                ws[f'{col_letter}32'] = f"={col_letter}30-{col_letter}31" # Net Income
                
                # Supporting Schedules
                ws[f'{col_letter}71'] = f"={prev_letter}41" # Beg Net PP&E
                ws[f'{col_letter}72'] = f"={col_letter}21*{col_letter}13" # Capex
                ws[f'{col_letter}73'] = f"={col_letter}71*{col_letter}14" # Depr
                ws[f'{col_letter}74'] = f"={col_letter}71+{col_letter}72-{col_letter}73" # Ending PP&E
                
                ws[f'{col_letter}75'] = f"={prev_letter}45" # Beg Term Loan
                ws[f'{col_letter}76'] = f"=MIN({col_letter}75, 15)" # Scheduled repayment ₹15 Cr/yr
                ws[f'{col_letter}77'] = f"={col_letter}75-{col_letter}76" # Ending Term Loan
                ws[f'{col_letter}78'] = f"=AVERAGE({col_letter}75, {col_letter}77)" # Average Term Loan
                
                ws[f'{col_letter}79'] = f"={col_letter}21*({col_letter}10/365)" # AR
                ws[f'{col_letter}80'] = f"={col_letter}22*({col_letter}11/365)" # Inventory
                ws[f'{col_letter}81'] = f"={col_letter}22*({col_letter}12/365)" # AP
                ws[f'{col_letter}82'] = f"={col_letter}79+{col_letter}80-{col_letter}81" # NWC
                ws[f'{col_letter}83'] = f"={col_letter}82-{prev_letter}82" if col_letter != 'E' else f"={col_letter}82-({prev_letter}36+{prev_letter}37-{prev_letter}43)" # ΔNWC
                
                # Cash Flow Statement
                ws[f'{col_letter}55'] = f"={col_letter}32" # Net Income
                ws[f'{col_letter}56'] = f"={col_letter}26" # D&A
                ws[f'{col_letter}57'] = f"=-({col_letter}79-{prev_letter}36)" # - ΔAR
                ws[f'{col_letter}58'] = f"=-({col_letter}80-{prev_letter}37)" # - ΔInv
                ws[f'{col_letter}59'] = f"={col_letter}81-{prev_letter}43" # + ΔAP
                ws[f'{col_letter}60'] = f"=SUM({col_letter}55:{col_letter}59)" # CFO
                ws[f'{col_letter}62'] = f"=-{col_letter}72" # Capex (negative)
                ws[f'{col_letter}64'] = f"=-{col_letter}76" # Repayment (negative)
                ws[f'{col_letter}65'] = f"=-({col_letter}55*{col_letter}17)" # Dividend (negative)
                ws[f'{col_letter}66'] = f"={col_letter}60+{col_letter}62+{col_letter}64+{col_letter}65" # Net Change
                ws[f'{col_letter}67'] = f"={prev_letter}35" # Beg Cash
                ws[f'{col_letter}68'] = f"={col_letter}66+{col_letter}67" # End Cash
                
                # Balance Sheet
                ws[f'{col_letter}35'] = f"={col_letter}68" # Cash = End Cash from CFS
                ws[f'{col_letter}36'] = f"={col_letter}79" # AR
                ws[f'{col_letter}37'] = f"={col_letter}80" # Inventory
                ws[f'{col_letter}38'] = f"=SUM({col_letter}35:{col_letter}37)" # Total CA
                ws[f'{col_letter}39'] = f"={prev_letter}39+{col_letter}72" # Gross PP&E
                ws[f'{col_letter}40'] = f"={prev_letter}40-{col_letter}73" # Acc Depr
                ws[f'{col_letter}41'] = f"={col_letter}74" # Net PP&E
                ws[f'{col_letter}42'] = f"={col_letter}38+{col_letter}41" # Total Assets
                ws[f'{col_letter}43'] = f"={col_letter}81" # AP
                ws[f'{col_letter}44'] = f"={col_letter}43" # Total CL
                ws[f'{col_letter}45'] = f"={col_letter}77" # Term Loan
                ws[f'{col_letter}46'] = f"={col_letter}44+{col_letter}45" # Total Liab
                ws[f'{col_letter}47'] = f"={prev_letter}47" # Share Capital
                ws[f'{col_letter}48'] = f"={prev_letter}48+{col_letter}32+{col_letter}65" # RE = Beg RE + NI - Div (Div is negative in CFS)
                ws[f'{col_letter}49'] = f"={col_letter}47+{col_letter}48" # Equity
                ws[f'{col_letter}50'] = f"={col_letter}46+{col_letter}49" # Total Liab & Equity
                ws[f'{col_letter}51'] = f"=ROUND({col_letter}42-{col_letter}50, 4)" # Check
                
                # Format numbers
                for r in range(21, 84):
                    ws.cell(row=r, column=col_idx_for(col_letter)).number_format = '#,##0.00'
                    ws.cell(row=r, column=col_idx_for(col_letter)).font = BLACK_FONT
                ws[f'{col_letter}51'].fill = GREEN_CHECK
                ws[f'{col_letter}51'].font = BOLD_BLACK
        else:
            # Starter workbook: add guidance and empty fill
            for col_letter in ['E', 'F', 'G']:
                for r in range(21, 84):
                    if r in section_headers:
                        continue
                    cell = ws.cell(row=r, column=col_idx_for(col_letter))
                    cell.fill = YELLOW_FILL
                    cell.value = ""
                    cell.border = THIN_BORDER
        
        # Column dimensions
        ws.column_dimensions['B'].width = 46
        ws.column_dimensions['C'].width = 14
        ws.column_dimensions['D'].width = 14
        ws.column_dimensions['E'].width = 14
        ws.column_dimensions['F'].width = 14
        ws.column_dimensions['G'].width = 14
        
        path = f"public/downloads/m4-excel-three-statement-build-{mode}.xlsx"
        wb.save(path)
        print(f"Saved: {path}")

def col_idx_for(letter):
    return ord(letter) - ord('A') + 1

if __name__ == '__main__':
    create_workbooks()
