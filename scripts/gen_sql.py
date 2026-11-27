"""Generate the fictional advisory dataset: public/data/ps.db (SQLite) + public/data/csv/*.csv. Fixed seed.

Tables: portfolio_companies, monthly_kpis, customers, transactions, deals. INR; money in crore (cr) for company-level
tables and in rupees for customer-level transactions. Deliberate data-quality traps are documented in scripts/README.md.
Run: .venv/bin/python scripts/gen_sql.py
"""
import csv, os, random, sqlite3
from datetime import date, timedelta

HERE = os.path.dirname(os.path.abspath(__file__))
PUB = os.path.join(HERE, "..", "public", "data")
DB = os.path.join(PUB, "ps.db")
CSV = os.path.join(PUB, "csv")
rng = random.Random(20261130)

COMPANIES = [  # id, name, sector, city, founded, stage, invested_cr, stake, entry
    (1, "Surya Agritech", "Agritech", "Gurugram", 2017, "Growth", 120.0, 18.5, "2022-04-12"),
    (2, "Nimbus Pay", "Fintech", "Bengaluru", 2018, "Growth", 210.0, 12.0, "2022-09-03"),
    (3, "Kaveri Cold Chain", "Logistics", "Chennai", 2015, "Buyout", 340.0, 60.0, "2021-11-20"),
    (4, "Arogya Labs", "Healthtech", "Hyderabad", 2019, "Early", 45.0, 22.0, "2023-02-14"),
    (5, "Vasudha Home", "Consumer", "Mumbai", 2016, "Growth", 150.0, 25.0, "2022-06-30"),
    (6, "Rajdhani Freight Tech", "Logistics", "Delhi", 2014, "Buyout", 280.0, 51.0, "2021-08-05"),
    (7, "Lotus Learning", "Edtech", "Pune", 2018, "Early", 60.0, 30.0, "2023-05-18"),
    (8, "Trident Solar", "Energy", "Ahmedabad", 2013, "Buyout", 410.0, 49.0, "2020-12-09"),
    (9, "Sahyadri Foods", "Consumer", "Kochi", 2012, "Growth", 95.0, 20.0, "2022-01-25"),
    (10, "Orion SaaS", "Software", "Noida", 2019, "Growth", 130.0, 16.0, "2023-08-02"),
    (11, "Malabar Spices Co", "Consumer", "Kozhikode", 2011, "Mature", 70.0, 35.0, "2021-03-16"),
    (12, "Deccan MedDevices", "Healthtech", "Bengaluru", 2016, "Growth", 175.0, 28.0, "2023-10-11"),
]
BASE_REV = {1: 14, 2: 22, 3: 40, 4: 3, 5: 18, 6: 35, 7: 5, 8: 48, 9: 12, 10: 9, 11: 8, 12: 15}
MONTHS = [f"{2024 + (i // 12)}-{i % 12 + 1:02d}" for i in range(30)]  # 2024-01 .. 2026-06
SEGMENTS = ["SMB", "Mid-market", "Enterprise", "Consumer"]
CHANNELS = ["Referral", "Paid ads", "Outbound", "Organic", "Partner"]
CITIES = ["Delhi", "Mumbai", "Bengaluru", "Hyderabad", "Pune", "Chennai", "Kolkata", "Jaipur", "Lucknow", "Surat"]
PRODUCTS = ["Starter", "Standard", "Premium", "Add-on"]
FIRST = ["Aarav", "Diya", "Kabir", "Meera", "Rohan", "Ishita", "Vihaan", "Ananya", "Arjun", "Saanvi", "Rahul", "Priya", "Neha", "Karan", "Tara", "Imran", "Sneha", "Vikram"]
LAST = ["Sharma", "Iyer", "Nair", "Gupta", "Reddy", "Khan", "Patel", "Das", "Mehta", "Bose", "Singh", "Joshi"]
DEAL_TYPES = ["Add-on acquisition", "Follow-on funding", "Partial exit", "Debt refinancing", "Strategic partnership"]
STAGES = ["Sourcing", "Diligence", "Negotiation", "Signed", "Closed", "Dropped"]
ANALYSTS = ["Neha Kapoor", "Rohit Bansal", "Sana Qureshi", "Dev Malhotra"]


def d(s): return date.fromisoformat(s)


def build():
    kpis = []
    for cid, *_ in COMPANIES:
        rev = BASE_REV[cid] * rng.uniform(.9, 1.1)
        gm = rng.uniform(28, 62); hc = int(BASE_REV[cid] * rng.uniform(15, 30)); cash = BASE_REV[cid] * rng.uniform(1.5, 4)
        g = rng.uniform(.008, .028)
        for i, m in enumerate(MONTHS):
            rev *= 1 + g + rng.uniform(-.03, .03) + (0.03 if m.endswith(("-03", "-12")) else 0)
            gm = min(75, max(20, gm + rng.uniform(-1.2, 1.5)))
            ebitda = rev * (gm - rng.uniform(25, 45)) / 100
            hc = max(10, int(hc * (1 + rng.uniform(-.01, .03))))
            cash = max(.5, cash + ebitda * .6 + rng.uniform(-1, 1))
            kpis.append([cid, m, round(rev, 2), round(gm, 1), round(ebitda, 2), hc, round(cash, 2)])
    # traps: NULL cash for some months, one fully duplicated row, one NULL gross margin
    for k in rng.sample(range(len(kpis)), 9): kpis[k][6] = None
    kpis[40][3] = None
    kpis.append(list(kpis[100])); kpis.append(list(kpis[205]))

    customers, txns = [], []
    cust_company = [1, 2, 2, 3, 4, 5, 5, 7, 9, 10, 10, 12]
    cid_n = 0
    for n in range(300):
        cid_n += 1
        comp = rng.choice(cust_company)
        mi = min(int(rng.expovariate(1 / 9)), 29) if rng.random() > .25 else rng.randint(0, 29)
        signup = d(MONTHS[mi] + "-01") + timedelta(days=rng.randint(0, 27))
        nm = f"{rng.choice(FIRST)} {rng.choice(LAST)}"
        email = f"{nm.lower().replace(' ', '.')}{cid_n % 37}@example.in"
        city = rng.choice(CITIES) if rng.random() > .06 else None
        seg = rng.choices(SEGMENTS, [4, 3, 1.5, 4])[0]
        customers.append([cid_n, comp, nm, email, seg, city, signup.isoformat(), None, rng.choice(CHANNELS)])
    # churn
    for c in customers:
        if rng.random() < .28:
            s = d(c[6]) + timedelta(days=rng.randint(60, 540))
            if s <= date(2026, 6, 30): c[7] = s.isoformat()
    # duplicate people: same email re-registered later with new id (dedup trap)
    for src in rng.sample(customers[:250], 14):
        cid_n += 1
        dup = list(src); dup[0] = cid_n; dup[6] = (d(src[6]) + timedelta(days=rng.randint(1, 20))).isoformat(); dup[7] = None
        customers.append(dup)
    tid = 0
    for c in customers:
        start = d(c[6]); end = d(c[7]) if c[7] else date(2026, 6, 30)
        seg_amt = {"SMB": 18000, "Mid-market": 60000, "Enterprise": 250000, "Consumer": 2500}[c[4]]
        m = date(start.year, start.month, 1)
        p_active = rng.uniform(.55, .95)
        while m <= end:
            if rng.random() < p_active:
                tid += 1
                dt = m + timedelta(days=rng.randint(0, 27))
                if start <= dt <= end:
                    amt = round(seg_amt * rng.uniform(.6, 1.5), 0)
                    status = rng.choices(["Success", "Failed", "Refunded"], [90, 7, 3])[0]
                    txns.append([tid, c[0], dt.isoformat(), amt, status, rng.choice(PRODUCTS)])
            m = date(m.year + (m.month // 12), m.month % 12 + 1, 1)
            p_active = max(.2, p_active - rng.uniform(0, .03))
    for t in rng.sample(txns, 12): t[3] = None  # NULL amounts
    for t in rng.sample(txns, 14): txns.append(list(t))  # exact duplicate rows
    deals = []
    for i in range(1, 41):
        comp = rng.randint(1, 12)
        deals.append([i, comp, rng.choice(DEAL_TYPES), (date(2024, 1, 1) + timedelta(days=rng.randint(0, 900))).isoformat(),
                      round(rng.uniform(5, 400), 1), rng.choices(STAGES, [2, 3, 2, 2, 4, 1])[0], rng.choice(ANALYSTS)])
    for r in deals:
        if r[5] == "Sourcing" and rng.random() < .5: r[4] = None
    return kpis, customers, txns, deals


SCHEMA = """
CREATE TABLE portfolio_companies(company_id INTEGER PRIMARY KEY, name TEXT NOT NULL, sector TEXT, city TEXT, founded_year INTEGER,
  stage TEXT, invested_cr REAL, stake_pct REAL, entry_date TEXT);
CREATE TABLE monthly_kpis(company_id INTEGER, month TEXT, revenue_cr REAL, gross_margin_pct REAL, ebitda_cr REAL, headcount INTEGER, cash_cr REAL);
CREATE TABLE customers(customer_id INTEGER PRIMARY KEY, company_id INTEGER, name TEXT, email TEXT, segment TEXT, city TEXT,
  signup_date TEXT, churn_date TEXT, acquisition_channel TEXT);
CREATE TABLE transactions(txn_id INTEGER, customer_id INTEGER, txn_date TEXT, amount_inr REAL, status TEXT, product TEXT);
CREATE TABLE deals(deal_id INTEGER PRIMARY KEY, company_id INTEGER, deal_type TEXT, announced_date TEXT, value_cr REAL, stage TEXT, owner_analyst TEXT);
"""


def main():
    kpis, customers, txns, deals = build()
    os.makedirs(CSV, exist_ok=True)
    if os.path.exists(DB): os.remove(DB)
    con = sqlite3.connect(DB)
    con.executescript(SCHEMA)
    con.executemany("INSERT INTO portfolio_companies VALUES (?,?,?,?,?,?,?,?,?)", COMPANIES)
    con.executemany("INSERT INTO monthly_kpis VALUES (?,?,?,?,?,?,?)", kpis)
    con.executemany("INSERT INTO customers VALUES (?,?,?,?,?,?,?,?,?)", customers)
    con.executemany("INSERT INTO transactions VALUES (?,?,?,?,?,?)", txns)
    con.executemany("INSERT INTO deals VALUES (?,?,?,?,?,?,?)", deals)
    con.commit()
    for t in ["portfolio_companies", "monthly_kpis", "customers", "transactions", "deals"]:
        cur = con.execute(f"SELECT * FROM {t}")
        cols = [x[0] for x in cur.description]
        with open(os.path.join(CSV, t + ".csv"), "w", newline="") as f:
            w = csv.writer(f); w.writerow(cols); w.writerows(cur.fetchall())
        print(t, con.execute(f"SELECT COUNT(*) FROM {t}").fetchone()[0])
    con.execute("VACUUM"); con.close()
    print("db size KB", os.path.getsize(DB) // 1024)


if __name__ == "__main__":
    main()
