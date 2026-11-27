"""Generate fictional trading comps (10 peers) and precedent transactions (6). INR crore. Fixed seed.

Run: .venv/bin/python scripts/gen_comps.py  ->  src/data/companies/comps.json, precedents.json
"""
import json, os, random, statistics, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from solvers import *  # noqa

OUT = os.path.join(HERE, "..", "src", "data", "companies")
rng = random.Random(20261129)
r1 = lambda x: round(x, 1)
r2 = lambda x: round(x, 2)

PEERS = [  # name, ticker, sector, revenue, ebitda margin, d&a % rev, net debt style, pe-ish multiple driver
    ("Bharatiya Agro Foods", "BAGF", "Packaged foods", 4200, .17, .035),
    ("Kalyani Hearth Consumer", "KHCL", "Home and personal care", 6100, .21, .030),
    ("Sundaram Freshmart", "SFML", "Packaged foods", 2900, .14, .032),
    ("Ganga Valley Beverages", "GVBL", "Beverages", 3500, .24, .040),
    ("Oriental Spice Traders", "OSTL", "Packaged foods", 1800, .15, .028),
    ("Himalaya Naturals", "HNAT", "Home and personal care", 2300, .19, .026),
    ("Deccan Dairy Products", "DDPL", "Dairy", 5400, .11, .030),
    ("Malabar Snacks", "MSNK", "Packaged foods", 1500, .16, .045),
    ("Konkan Coastal Foods", "KCFL", "Packaged foods", 3200, .13, .034),
    ("Vindhya Consumer Brands", "VCBL", "Home and personal care", 7300, .22, .029),
]


def peers():
    rows = []
    for name, tick, sector, rev, em, da in PEERS:
        rev = r1(rev * rng.uniform(.97, 1.03)); ebitda = r1(rev * (em + rng.uniform(-.01, .01)))
        d_a = r1(rev * da); ebit = r1(ebitda - d_a)
        debt = r1(ebitda * rng.uniform(.3, 1.8)); cash = r1(ebitda * rng.uniform(.2, 1.0))
        interest = r1(debt * .09); ni = r1((ebit - interest) * .75)
        minorities = r1(rng.choice([0, 0, 0, 1]) * ebitda * rng.uniform(.05, .2))
        shares = r2(rng.uniform(15, 90))  # crore shares
        pe_target = rng.uniform(22, 44)
        price = round(ni * pe_target / shares, 1)
        mcap = r1(price * shares)
        book = r1(ni / rng.uniform(.12, .22))
        ev = r1(ev_from_equity(mcap, debt, cash, minorities))
        rows.append(dict(name=name, ticker=tick, sector=sector, sharePrice=price, sharesCr=shares, marketCap=mcap, debt=debt, cash=cash,
                         minorities=minorities, enterpriseValue=ev, revenue=rev, ebitda=ebitda, ebit=ebit, netIncome=ni, bookValue=book,
                         evRevenue=r2(multiple(ev, rev)), evEbitda=r2(multiple(ev, ebitda)), evEbit=r2(multiple(ev, ebit)),
                         pe=r2(multiple(mcap, ni)), pb=r2(multiple(mcap, book)),
                         ebitdaMarginPct=r2(ebitda_margin(ebitda, rev) * 100), netDebtEbitda=r2((debt - cash) / ebitda)))
    return rows


def stats(rows, key):
    v = [r[key] for r in rows]
    return dict(min=min(v), q1=r2(statistics.quantiles(v, n=4)[0]), median=r2(statistics.median(v)), mean=r2(statistics.mean(v)),
                q3=r2(statistics.quantiles(v, n=4)[2]), max=max(v))


DEALS = [
    ("Aarav Packaging Ltd", "Zenith Industrial Holdings", "FY23", "Packaging", 100, 1450, 1.0, 0.18),
    ("Pushkar Dairy Co-op Brands", "Bharatiya Agro Foods", "FY23", "Dairy", 74, 2100, 0.9, 0.11),
    ("Lotus Health Diagnostics", "Meridian Care Partners", "FY24", "Healthcare services", 51, 3200, 1.6, 0.22),
    ("Trident Logistics Parks", "Orion Infra Capital", "FY24", "Logistics", 100, 2750, 3.2, 0.40),
    ("Sahyadri Beverages", "Ganga Valley Beverages", "FY25", "Beverages", 60, 1280, 1.4, 0.20),
    ("Kiran Cloud Systems", "Nimbus Cloudworks Pvt Ltd", "FY26", "Software", 100, 960, 4.5, 0.19),
]


def precedents():
    out = []
    for tgt, acq, fy, sector, stake, ev, evrev, em in DEALS:
        ev = r1(ev * rng.uniform(.95, 1.05)); rev = r1(ev / evrev); ebitda = r1(rev * em)
        debt = r1(ebitda * rng.uniform(.5, 2)); cash = r1(ebitda * rng.uniform(.1, .6))
        eq = r1(equity_from_ev(ev, debt, cash))
        premium = r1(rng.uniform(8, 32))
        out.append(dict(target=tgt, acquirer=acq, fiscalYear=fy, sector=sector, stakeAcquiredPct=stake, enterpriseValue=ev, targetDebt=debt,
                        targetCash=cash, impliedEquityValue=eq, targetRevenue=rev, targetEbitda=ebitda,
                        evRevenue=r2(multiple(ev, rev)), evEbitda=r2(multiple(ev, ebitda)), controlPremiumPct=premium,
                        considerationForStake=r1(eq * stake / 100)))
    return out


def main():
    rows = peers()
    comps = dict(currency="INR crore", fictional=True, note="All companies fictional. Market data is synthetic (fixed seed).",
                 peers=rows, summary={k: stats(rows, k) for k in ["evRevenue", "evEbitda", "evEbit", "pe", "pb"]})
    for r in rows:
        assert abs(r["enterpriseValue"] - (r["marketCap"] + r["debt"] - r["cash"] + r["minorities"])) < 0.2
        assert r["ebit"] > 0 and r["netIncome"] > 0
    pr = precedents()
    for p in pr:
        assert abs(p["enterpriseValue"] - (p["impliedEquityValue"] + p["targetDebt"] - p["targetCash"])) < 0.2
    os.makedirs(OUT, exist_ok=True)
    json.dump(comps, open(os.path.join(OUT, "comps.json"), "w"), indent=1)
    json.dump(dict(currency="INR crore", fictional=True, deals=pr,
                   summary={k: stats(pr, k) for k in ["evRevenue", "evEbitda", "controlPremiumPct"]}),
              open(os.path.join(OUT, "precedents.json"), "w"), indent=1)
    for r in rows: print(f"{r['ticker']:5s} EV {r['enterpriseValue']:9.1f}  EV/EBITDA {r['evEbitda']:5.1f}  P/E {r['pe']:5.1f}")
    print("OK comps + precedents written")


if __name__ == "__main__":
    main()
