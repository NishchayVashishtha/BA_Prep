"""Generate 6 fictional Indian companies (FY22-FY26, INR crore) with linked, balancing statements.

Run: .venv/bin/python scripts/gen_companies.py
Writes src/data/companies/<slug>.json and index.json. Asserts: balance sheet balances, CFS reconciles to change
in cash, closing cash = BS cash, retained earnings roll-forward, PP&E roll-forward. All companies are fictional.
"""
import json, os, random, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from solvers import *  # noqa

OUT = os.path.join(HERE, "..", "src", "data", "companies")
YEARS = ["FY22", "FY23", "FY24", "FY25", "FY26"]
SEED = 20261128
r2 = lambda x: round(x, 2)

# Each spec: per-year lists (5 values) for drivers. Money in INR crore. "days" on 365-day basis.
SPECS = [
    dict(slug="surabhi-foods", name="Surabhi Foods Ltd", sector="FMCG (packaged foods)",
         desc="Fictional packaged-foods maker selling staples and snacks through distributors. Stable, cash-generative, high payout.",
         rev0=2400, growth=[.11, .12, .10, .09, .10], gm=[.44, .43, .45, .46, .46], emp=[.09] * 5, oth=[.20, .20, .19, .19, .19],
         dso=[22, 22, 21, 21, 20], dio=[48, 50, 47, 46, 45], dpo=[55, 56, 57, 58, 58], oca=.03, ocl=.07,
         ppe_ratio=.45, dep=.09, capex=[.06, .06, .05, .05, .05], intang=120, tax=.25, rate=.09,
         debt0=(150, 100), dstd=[-20, -20, -20, -10, 0], dltd=[-30, -30, -20, -20, -10], payout=.50, equity_issue=[0] * 5, other_inc=.004, sc=60,
         notes=["Clean benchmark company: growth, margins, working capital and cash conversion are all consistent.",
                "Use for ratio analysis, DuPont and a straightforward FCFF/DCF build."]),
    dict(slug="nimbus-cloudworks", name="Nimbus Cloudworks Pvt Ltd", sector="SaaS (enterprise software)",
         desc="Fictional B2B SaaS vendor with annual-upfront billing (large deferred revenue), high gross margin and heavy employee cost.",
         rev0=300, growth=[.38, .34, .30, .26, .24], gm=[.74, .75, .76, .77, .78], emp=[.46, .44, .42, .40, .38], oth=[.20, .18, .17, .16, .15],
         dso=[60, 58, 56, 55, 54], dio=[0] * 5, dpo=[40, 40, 38, 38, 36], oca=.04, ocl=.28,
         ppe_ratio=.12, dep=.20, capex=[.05, .04, .04, .03, .03], intang=25, tax=.25, rate=.10,
         debt0=(0, 20), dstd=[0] * 5, dltd=[0, 0, -5, -5, -5], payout=0.0, equity_issue=[40, 0, 0, 0, 0], other_inc=.010, sc=90,
         notes=["Deferred revenue sits in other current liabilities (about 28% of revenue), so working capital is a source of cash while growing.",
                "Operating leverage story: employee cost falls from 46% to 38% of revenue; EBITDA margin expands each year.",
                "Good for rule-of-40, LTV/CAC and DCF with high growth fading to terminal."]),
    dict(slug="rajdhani-freightways", name="Rajdhani Freightways Ltd", sector="Logistics (surface transport)",
         desc="Fictional road-freight and warehousing operator. Asset-heavy, thin margin, high capex and debt.",
         rev0=1800, growth=[.14, .12, .10, .11, .09], gm=[.31, .30, .31, .32, .32], emp=[.12] * 5, oth=[.09, .09, .09, .08, .08],
         dso=[48, 47, 46, 46, 45], dio=[6, 6, 6, 6, 6], dpo=[38, 38, 40, 40, 41], oca=.03, ocl=.04,
         ppe_ratio=.55, dep=.10, capex=[.10, .09, .09, .08, .08], intang=30, tax=.25, rate=.095,
         debt0=(120, 420), dstd=[10, 0, 0, -10, 0], dltd=[90, 80, 60, 40, 20], payout=.15, equity_issue=[0] * 5, other_inc=.002, sc=150,
         notes=["Asset-heavy: net PP&E is more than half of revenue and capex stays high; FCFF is thin even with healthy EBITDA.",
                "Use for capital-intensity, debt capacity (interest cover) and EV/EBITDA versus EV/EBIT discussions."]),
    dict(slug="arogya-lifesciences", name="Arogya Lifesciences Ltd", sector="Pharma (formulations and API)",
         desc="Fictional formulations and API manufacturer with domestic and export sales. High gross margin, large R&D inside other opex.",
         rev0=1500, growth=[.13, .15, .12, .14, .12], gm=[.62, .63, .62, .64, .64], emp=[.14] * 5, oth=[.26, .26, .25, .25, .25],
         dso=[68, 66, 66, 65, 64], dio=[95, 92, 90, 90, 88], dpo=[60, 60, 62, 62, 62], oca=.05, ocl=.06,
         ppe_ratio=.60, dep=.08, capex=[.08, .07, .07, .06, .06], intang=200, tax=.24, rate=.085,
         debt0=(80, 250), dstd=[0, 0, -10, -10, 0], dltd=[-20, -30, -30, -30, -20], payout=.20, equity_issue=[0] * 5, other_inc=.006, sc=80,
         notes=["Long cash cycle by design: inventory (raw materials, finished batches) and export receivables dominate working capital.",
                "Deleveraging story: long-term debt is repaid every year from internal accruals."]),
    dict(slug="vasudha-retail", name="Vasudha Retail Ltd", sector="Retail (apparel and home)",
         desc="Fictional omnichannel apparel and home retailer with owned and franchised stores.",
         rev0=2000, growth=[.20, .17, .13, .12, .08], gm=[.40, .40, .40, .39, .39], emp=[.10, .10, .11, .11, .12], oth=[.19, .19, .19, .20, .21],
         dso=[6, 6, 6, 7, 7], dio=[58, 62, 74, 86, 98], dpo=[44, 47, 55, 64, 72], oca=.03, ocl=.05,
         ppe_ratio=.40, dep=.12, capex=[.07, .07, .07, .06, .06], intang=60, tax=.25, rate=.10,
         debt0=(100, 150), dstd=[0, 20, 40, 60, 70], dltd=[0, 0, 0, 0, 0], payout=.40, equity_issue=[0] * 5, other_inc=.005, sc=100,
         redflags=["Inventory days balloon from 58 to 98 while revenue growth decelerates from about 20% to 8%: stock is building faster than sales (slow-moving or obsolete stock risk; markdown and write-down exposure).",
                   "Supplier stretch: payable days rise from 44 to 72, so the inventory build is being financed by suppliers and short-term debt; short-term borrowings rise every year.",
                   "Dividend payout stays at 40% of profit even though CFO is being squeezed: dividends are increasingly funded by borrowings.",
                   "Diligence questions: ageing of inventory by season, provisioning policy, supplier-finance and any reverse factoring, store-level sell-through."]),
    dict(slug="kaveri-precision", name="Kaveri Precision Components Ltd", sector="Manufacturing (auto and industrial components)",
         desc="Fictional tier-2 component maker supplying OEMs. Moderate margins, credit sales to a few large customers.",
         rev0=1600, growth=[.12, .10, .09, .09, .08], gm=[.33, .33, .33, .32, .32], emp=[.11] * 5, oth=[.10, .10, .10, .10, .11],
         dso=[52, 62, 74, 87, 98], dio=[62, 63, 64, 66, 68], dpo=[50, 50, 49, 48, 47], oca=.03, ocl=.04,
         ppe_ratio=.50, dep=.09, capex=[.07, .06, .06, .05, .05], intang=40, tax=.25, rate=.10,
         debt0=(120, 300), dstd=[0, 40, 60, 80, 90], dltd=[0, 0, 0, 0, 0], payout=.25, equity_issue=[0] * 5, other_inc=.004, sc=120,
         redflags=["Receivables growing much faster than revenue: DSO rises from 52 to 98 days while revenue growth stays below 10% and slows to about 8%. Possible channel stuffing, extended credit to win orders, disputed or uncollectable balances.",
                   "Earnings quality: profit after tax holds up (about 78 to 83 crore) but CFO collapses from 125 crore to 38 crore and falls well below PAT; cash conversion deteriorates and closing cash is nearly exhausted.",
                   "Short-term borrowings are rising to fund the receivable build; interest cover compresses.",
                   "Diligence questions: receivable ageing, top-5 customer concentration, credit notes after year-end, bad-debt provisioning policy, any related-party sales."]),
]


def build(spec, rng):
    n = 5
    g = [x + rng.uniform(-.004, .004) for x in spec["growth"]]
    rev = []
    prev = spec["rev0"]
    for i in range(n):
        prev = prev * (1 + g[i]); rev.append(r2(prev))
    rev0 = spec["rev0"]

    def wc(rev_, cogs_, i):
        ar = r2(rev_ * spec["dso"][i] / 365)
        inv = r2(cogs_ * spec["dio"][i] / 365)
        ap = r2(cogs_ * spec["dpo"][i] / 365)
        return ar, inv, ap

    # opening balance sheet (end FY21) using FY22 days approximations, FY21 revenue base
    cogs0 = rev0 * (1 - spec["gm"][0])
    ar0, inv0, ap0 = wc(rev0, cogs0, 0)
    ppe0 = r2(rev0 * spec["ppe_ratio"])
    oca0 = r2(rev0 * spec["oca"]); ocl0 = r2(rev0 * spec["ocl"])
    std0, ltd0 = spec["debt0"]; cash0 = r2(rev0 * .06 + 20)
    intang = spec["intang"]
    assets0 = cash0 + ar0 + inv0 + oca0 + ppe0 + intang
    liab0 = ap0 + ocl0 + std0 + ltd0
    sc = spec["sc"]
    res0 = r2(assets0 - liab0 - sc)
    opening = dict(cash=cash0, receivables=ar0, inventory=inv0, other_current_assets=oca0, net_ppe=ppe0, intangibles=intang,
                   payables=ap0, other_current_liabilities=ocl0, short_term_debt=std0, long_term_debt=ltd0,
                   share_capital=sc, reserves=res0)

    IS = {k: [] for k in ["revenue", "cogs", "gross_profit", "employee_cost", "other_opex", "ebitda", "depreciation", "ebit",
                          "other_income", "interest", "pbt", "tax", "pat"]}
    BS = {k: [] for k in ["cash", "receivables", "inventory", "other_current_assets", "total_current_assets", "net_ppe", "intangibles",
                          "total_assets", "payables", "other_current_liabilities", "short_term_debt", "long_term_debt",
                          "total_liabilities", "share_capital", "reserves", "total_equity", "total_equity_and_liabilities"]}
    CF = {k: [] for k in ["pat", "depreciation", "chg_receivables", "chg_inventory", "chg_other_current_assets", "chg_payables",
                          "chg_other_current_liabilities", "cfo", "capex", "cfi", "net_borrowing_short", "net_borrowing_long",
                          "equity_issued", "dividends", "cff", "net_change_in_cash", "opening_cash", "closing_cash"]}
    dividends = []
    p = dict(opening)
    for i in range(n):
        gm = spec["gm"][i] + rng.uniform(-.003, .003)
        cogs = r2(rev[i] * (1 - gm)); gp = r2(rev[i] - cogs)
        emp = r2(rev[i] * spec["emp"][i]); oth = r2(rev[i] * spec["oth"][i])
        ebitda = r2(gp - emp - oth)
        dep = r2(p["net_ppe"] * spec["dep"] + rev[i] * 0.003)
        ebit = r2(ebitda - dep)
        std = r2(p["short_term_debt"] + spec["dstd"][i]); ltd = r2(p["long_term_debt"] + spec["dltd"][i])
        interest = r2(spec["rate"] * ((p["short_term_debt"] + p["long_term_debt"] + std + ltd) / 2))
        oi = r2(spec["other_inc"] * rev[i] + 0.02 * p["cash"])
        pbt = r2(ebit + oi - interest); tax = r2(max(pbt, 0) * spec["tax"]); pat = r2(pbt - tax)
        div = r2(max(pat, 0) * spec["payout"]); dividends.append(div)
        ar, inv, ap = wc(rev[i], cogs, i)
        oca = r2(rev[i] * spec["oca"]); ocl = r2(rev[i] * spec["ocl"])
        capex = r2(rev[i] * spec["capex"][i])
        ppe = r2(p["net_ppe"] + capex - dep)
        eqi = spec["equity_issue"][i]
        sc_ = p["share_capital"] + eqi
        res = r2(p["reserves"] + pat - div)
        # cash flow (indirect)
        d_ar, d_inv, d_oca = -(ar - p["receivables"]), -(inv - p["inventory"]), -(oca - p["other_current_assets"])
        d_ap, d_ocl = ap - p["payables"], ocl - p["other_current_liabilities"]
        cfo = r2(pat + dep + d_ar + d_inv + d_oca + d_ap + d_ocl)
        cfi = r2(-capex)
        b_s, b_l = r2(std - p["short_term_debt"]), r2(ltd - p["long_term_debt"])
        cff = r2(b_s + b_l + eqi - div)
        net = r2(cfo + cfi + cff)
        cash = r2(p["cash"] + net)
        assert cash > 0, (spec["slug"], YEARS[i], "negative cash", cash)
        tca = r2(cash + ar + inv + oca); ta = r2(tca + ppe + intang)
        tl = r2(ap + ocl + std + ltd); te = r2(sc_ + res)
        for k, v in dict(revenue=rev[i], cogs=cogs, gross_profit=gp, employee_cost=emp, other_opex=oth, ebitda=ebitda, depreciation=dep,
                         ebit=ebit, other_income=oi, interest=interest, pbt=pbt, tax=tax, pat=pat).items():
            IS[k].append(v)
        for k, v in dict(cash=cash, receivables=ar, inventory=inv, other_current_assets=oca, total_current_assets=tca, net_ppe=ppe,
                         intangibles=intang, total_assets=ta, payables=ap, other_current_liabilities=ocl, short_term_debt=std,
                         long_term_debt=ltd, total_liabilities=tl, share_capital=sc_, reserves=res, total_equity=te,
                         total_equity_and_liabilities=r2(tl + te)).items():
            BS[k].append(v)
        for k, v in dict(pat=pat, depreciation=dep, chg_receivables=r2(d_ar), chg_inventory=r2(d_inv), chg_other_current_assets=r2(d_oca),
                         chg_payables=r2(d_ap), chg_other_current_liabilities=r2(d_ocl), cfo=cfo, capex=-capex, cfi=cfi,
                         net_borrowing_short=b_s, net_borrowing_long=b_l, equity_issued=eqi, dividends=-div, cff=cff,
                         net_change_in_cash=net, opening_cash=p["cash"], closing_cash=cash).items():
            CF[k].append(v)
        p = dict(cash=cash, receivables=ar, inventory=inv, other_current_assets=oca, net_ppe=ppe, intangibles=intang, payables=ap,
                 other_current_liabilities=ocl, short_term_debt=std, long_term_debt=ltd, share_capital=sc_, reserves=res)
    return opening, IS, BS, CF


def check_company(c, tol=0.06):
    """Financial-integrity assertions. Also used by validate.py. Returns list of error strings."""
    errs = []
    IS, BS, CF, op = c["incomeStatement"], c["balanceSheet"], c["cashFlow"], c["openingBalanceSheet"]
    n = len(c["years"])
    for i in range(n):
        y = c["years"][i]
        if abs(BS["total_assets"][i] - BS["total_equity_and_liabilities"][i]) > tol:
            errs.append(f"{y}: balance sheet does not balance ({BS['total_assets'][i]} vs {BS['total_equity_and_liabilities'][i]})")
        s = sum(BS[k][i] for k in ["cash", "receivables", "inventory", "other_current_assets", "net_ppe", "intangibles"])
        if abs(s - BS["total_assets"][i]) > tol: errs.append(f"{y}: asset lines do not sum to total assets")
        s = sum(BS[k][i] for k in ["payables", "other_current_liabilities", "short_term_debt", "long_term_debt", "share_capital", "reserves"])
        if abs(s - BS["total_equity_and_liabilities"][i]) > tol: errs.append(f"{y}: liability+equity lines do not sum")
        if abs(CF["cfo"][i] + CF["cfi"][i] + CF["cff"][i] - CF["net_change_in_cash"][i]) > tol: errs.append(f"{y}: CFS sections do not sum to net change")
        prev_cash = op["cash"] if i == 0 else BS["cash"][i - 1]
        if abs(prev_cash + CF["net_change_in_cash"][i] - CF["closing_cash"][i]) > tol: errs.append(f"{y}: opening cash + net change != closing cash")
        if abs(CF["closing_cash"][i] - BS["cash"][i]) > tol: errs.append(f"{y}: CFS closing cash != balance sheet cash")
        if abs(CF["pat"][i] - IS["pat"][i]) > tol: errs.append(f"{y}: CFS PAT != income statement PAT")
        prev_res = op["reserves"] if i == 0 else BS["reserves"][i - 1]
        if abs(prev_res + IS["pat"][i] + CF["dividends"][i] - BS["reserves"][i]) > tol: errs.append(f"{y}: retained earnings roll-forward broken")
        prev_ppe = op["net_ppe"] if i == 0 else BS["net_ppe"][i - 1]
        if abs(prev_ppe - CF["capex"][i] - IS["depreciation"][i] - BS["net_ppe"][i]) > tol: errs.append(f"{y}: PP&E roll-forward broken")
        if abs(IS["revenue"][i] - IS["cogs"][i] - IS["gross_profit"][i]) > tol: errs.append(f"{y}: gross profit arithmetic")
        if abs(IS["gross_profit"][i] - IS["employee_cost"][i] - IS["other_opex"][i] - IS["ebitda"][i]) > tol: errs.append(f"{y}: EBITDA arithmetic")
        if abs(IS["ebitda"][i] - IS["depreciation"][i] - IS["ebit"][i]) > tol: errs.append(f"{y}: EBIT arithmetic")
        if abs(IS["ebit"][i] + IS["other_income"][i] - IS["interest"][i] - IS["pbt"][i]) > tol: errs.append(f"{y}: PBT arithmetic")
        if abs(IS["pbt"][i] - IS["tax"][i] - IS["pat"][i]) > tol: errs.append(f"{y}: PAT arithmetic")
        # working-capital change sign check
        pr = op["receivables"] if i == 0 else BS["receivables"][i - 1]
        if abs(-(BS["receivables"][i] - pr) - CF["chg_receivables"][i]) > tol: errs.append(f"{y}: receivables change not linked to CFS")
        pd_ = (op["short_term_debt"] + op["long_term_debt"]) if i == 0 else BS["short_term_debt"][i - 1] + BS["long_term_debt"][i - 1]
        if abs(BS["short_term_debt"][i] + BS["long_term_debt"][i] - pd_ - CF["net_borrowing_short"][i] - CF["net_borrowing_long"][i]) > tol:
            errs.append(f"{y}: debt change not linked to CFS")
    return errs


def ratios(IS, BS):
    out = {k: [] for k in ["revenue_growth_pct", "gross_margin_pct", "ebitda_margin_pct", "net_margin_pct", "dso", "dio", "dpo", "ccc",
                           "current_ratio", "debt_equity", "interest_cover", "roe_pct", "roce_pct"]}
    for i in range(len(IS["revenue"])):
        out["revenue_growth_pct"].append(None if i == 0 else r2(pct_change(IS["revenue"][i - 1], IS["revenue"][i])))
        out["gross_margin_pct"].append(r2(gross_margin(IS["revenue"][i], IS["cogs"][i]) * 100))
        out["ebitda_margin_pct"].append(r2(ebitda_margin(IS["ebitda"][i], IS["revenue"][i]) * 100))
        out["net_margin_pct"].append(r2(net_margin(IS["pat"][i], IS["revenue"][i]) * 100))
        a, b, c_ = dso(BS["receivables"][i], IS["revenue"][i]), dio(BS["inventory"][i], IS["cogs"][i]), dpo(BS["payables"][i], IS["cogs"][i])
        out["dso"].append(r2(a)); out["dio"].append(r2(b)); out["dpo"].append(r2(c_)); out["ccc"].append(r2(ccc(a, b, c_)))
        cl = BS["payables"][i] + BS["other_current_liabilities"][i] + BS["short_term_debt"][i]
        out["current_ratio"].append(r2(current_ratio(BS["total_current_assets"][i], cl)))
        out["debt_equity"].append(r2(debt_equity(BS["short_term_debt"][i] + BS["long_term_debt"][i], BS["total_equity"][i])))
        out["interest_cover"].append(r2(interest_cover(IS["ebit"][i], IS["interest"][i])))
        out["roe_pct"].append(r2(roe(IS["pat"][i], BS["total_equity"][i]) * 100))
        ce = BS["total_assets"][i] - BS["payables"][i] - BS["other_current_liabilities"][i] - BS["short_term_debt"][i]
        out["roce_pct"].append(r2(roce(IS["ebit"][i], ce) * 100))
    return out


def main():
    os.makedirs(OUT, exist_ok=True)
    rng = random.Random(SEED)
    index = []
    for spec in SPECS:
        opening, IS, BS, CF = build(spec, rng)
        c = dict(slug=spec["slug"], name=spec["name"], sector=spec["sector"], currency="INR crore", fictional=True,
                 description=spec["desc"], years=YEARS, incomeStatement=IS, balanceSheet=BS, cashFlow=CF, openingBalanceSheet=opening,
                 ratios=ratios(IS, BS), notes=spec["notes"] if "notes" in spec else [],
                 redFlags=spec.get("redflags", []))
        if spec.get("redflags"):
            c["notes"] = ["Contains deliberate due-diligence red-flag patterns; see redFlags."] + c["notes"]
        errs = check_company(c)
        assert not errs, (spec["slug"], errs)
        with open(os.path.join(OUT, spec["slug"] + ".json"), "w") as f:
            json.dump(c, f, indent=1, ensure_ascii=False)
        index.append(dict(slug=spec["slug"], name=spec["name"], sector=spec["sector"], years=YEARS, redFlags=bool(spec.get("redflags")),
                          revenueFY26=IS["revenue"][-1], patFY26=IS["pat"][-1]))
        print(f"{spec['slug']:24s} rev FY22->FY26 {IS['revenue'][0]:8.1f}->{IS['revenue'][-1]:8.1f}  PAT {IS['pat'][-1]:7.1f}  CFO {CF['cfo'][-1]:7.1f}  cash {BS['cash'][-1]:7.1f}")
    with open(os.path.join(OUT, "index.json"), "w") as f:
        json.dump(index, f, indent=1)
    print("OK: all statements balance and reconcile")


if __name__ == "__main__":
    main()
