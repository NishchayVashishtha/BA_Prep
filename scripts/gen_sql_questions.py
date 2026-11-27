"""Build m8 starter banks. Solution SQL/pandas is executed against public/data/ps.db / csv to produce `expected`.
Run after gen_sql.py: .venv/bin/python scripts/gen_sql_questions.py"""
import json, os, sqlite3
import pandas as pd, numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..")
DB = os.path.join(ROOT, "public", "data", "ps.db")
CSV = os.path.join(ROOT, "public", "data", "csv")
OUT = os.path.join(ROOT, "src", "content", "questions", "m8")

SQLQ = [  # (topic, difficulty, question, sql, hint, steps, mistake, tags, orderMatters)
 ("joins", "easy", "List the **top 5 portfolio companies by total successful transaction revenue** (rupees) across their customers. Return `name` and `total_inr` (sum of `amount_inr` where `status = 'Success'`), highest first.",
  "SELECT p.name, ROUND(SUM(t.amount_inr), 0) AS total_inr FROM transactions t JOIN customers c ON c.customer_id = t.customer_id JOIN portfolio_companies p ON p.company_id = c.company_id WHERE t.status = 'Success' GROUP BY p.name ORDER BY total_inr DESC LIMIT 5",
  "Chain two joins: transactions to customers to portfolio_companies. Filter status before grouping.",
  ["Join transactions to customers on customer_id, then customers to portfolio_companies on company_id.", "Filter `status = 'Success'` in WHERE (row level).", "GROUP BY company name, SUM the amount, ORDER BY total descending, LIMIT 5."],
  "Forgetting the status filter, or double counting because of duplicate transaction rows (see the dedup questions).", ["join", "group-by"], True),
 ("group-by-having", "easy", "Which (company, segment) pairs have **at least 15 customers**? Return `company_id`, `segment`, `n_customers`, ordered by `n_customers` descending then `company_id`, `segment`.",
  "SELECT company_id, segment, COUNT(*) AS n_customers FROM customers GROUP BY company_id, segment HAVING COUNT(*) >= 15 ORDER BY n_customers DESC, company_id, segment",
  "A condition on an aggregate belongs in HAVING, not WHERE.",
  ["GROUP BY both columns.", "Count rows per group with COUNT(*).", "Keep groups with HAVING COUNT(*) >= 15, then sort."],
  "Writing `WHERE COUNT(*) >= 15`, which is a syntax error because WHERE runs before grouping.", ["having"], True),
 ("group-by-having", "medium", "For each sector, find the **average gross margin (percent, 1 decimal)** across all monthly KPI rows, ignoring NULLs automatically, and keep only sectors with an average above 45. Return `sector`, `avg_gm`, ordered by `avg_gm` descending.",
  "SELECT p.sector, ROUND(AVG(k.gross_margin_pct), 1) AS avg_gm FROM monthly_kpis k JOIN portfolio_companies p ON p.company_id = k.company_id GROUP BY p.sector HAVING AVG(k.gross_margin_pct) > 45 ORDER BY avg_gm DESC, p.sector",
  "AVG skips NULLs. Repeat the aggregate in HAVING (aliases are not always allowed there).",
  ["Join KPIs to companies to get the sector.", "AVG(gross_margin_pct) per sector (NULLs ignored).", "HAVING AVG(...) > 45, ROUND in SELECT, ORDER BY."],
  "Treating NULL as zero (COALESCE) would drag the average down and change the answer.", ["null", "having"], True),
 ("cte", "medium", "Using a CTE, find companies whose **total revenue over all months** (`monthly_kpis.revenue_cr`, de-duplicated with SELECT DISTINCT first) is **above the average company total**. Return `name`, `total_rev_cr` (rounded to 1 decimal), highest first.",
  "WITH k AS (SELECT DISTINCT company_id, month, revenue_cr FROM monthly_kpis), tot AS (SELECT company_id, SUM(revenue_cr) AS total_rev FROM k GROUP BY company_id) SELECT p.name, ROUND(t.total_rev, 1) AS total_rev_cr FROM tot t JOIN portfolio_companies p ON p.company_id = t.company_id WHERE t.total_rev > (SELECT AVG(total_rev) FROM tot) ORDER BY total_rev_cr DESC",
  "Step 1 CTE: clean rows. Step 2 CTE: totals. Final SELECT compares to a scalar subquery on the second CTE.",
  ["monthly_kpis contains fully duplicated rows, so SELECT DISTINCT them in the first CTE.", "Sum revenue per company in a second CTE.", "Compare each total to (SELECT AVG(total_rev) FROM tot) and join names."],
  "Skipping the dedup step inflates the totals of the companies that have duplicate rows.", ["cte", "dedup"], True),
 ("window-row-number", "medium", "For each company, find its **single highest-revenue month** (de-duplicate first). Return `company_id`, `month`, `revenue_cr` for the winning row, ordered by `company_id`.",
  "WITH k AS (SELECT DISTINCT company_id, month, revenue_cr FROM monthly_kpis), r AS (SELECT company_id, month, revenue_cr, ROW_NUMBER() OVER (PARTITION BY company_id ORDER BY revenue_cr DESC) AS rn FROM k) SELECT company_id, month, revenue_cr FROM r WHERE rn = 1 ORDER BY company_id",
  "ROW_NUMBER() OVER (PARTITION BY ... ORDER BY ... DESC), then filter rn = 1 in an outer query.",
  ["Dedup in a CTE.", "Number rows per company by revenue descending.", "Keep rn = 1 in the outer query (window functions cannot be used in WHERE directly)."],
  "Using GROUP BY with MAX(revenue) and then being unable to return the month that goes with it.", ["window", "row_number"], True),
 ("window-running-total", "medium", "For company 3 (Kaveri Cold Chain) show **cumulative revenue by month** for 2025. Return `month`, `revenue_cr`, `cum_rev_cr` (running total since 2025-01), ordered by month. De-duplicate first.",
  "WITH k AS (SELECT DISTINCT company_id, month, revenue_cr FROM monthly_kpis WHERE company_id = 3 AND month LIKE '2025-%') SELECT month, revenue_cr, ROUND(SUM(revenue_cr) OVER (ORDER BY month), 2) AS cum_rev_cr FROM k ORDER BY month",
  "SUM(...) OVER (ORDER BY month) gives a running total.",
  ["Filter to company 3 and 2025 inside the CTE, DISTINCT to remove duplicates.", "Window SUM ordered by month accumulates.", "Round and order by month."],
  "Using GROUP BY instead of a window, which collapses the rows you want to keep.", ["window", "running-total"], True),
 ("window-lag", "medium", "For company 2 (Nimbus Pay), compute **month-on-month revenue growth percent** (1 decimal) for each month of 2025 using LAG. Return `month`, `revenue_cr`, `mom_pct`. The first row (Jan 2025) should use December 2024 as the previous month, so apply the filter after LAG.",
  "WITH k AS (SELECT DISTINCT company_id, month, revenue_cr FROM monthly_kpis WHERE company_id = 2), g AS (SELECT month, revenue_cr, LAG(revenue_cr) OVER (ORDER BY month) AS prev FROM k) SELECT month, revenue_cr, ROUND((revenue_cr - prev) * 100.0 / prev, 1) AS mom_pct FROM g WHERE month LIKE '2025-%' ORDER BY month",
  "Compute LAG over the full history first, then filter to 2025 in the outer query.",
  ["Dedup and keep all months for company 2.", "LAG(revenue_cr) OVER (ORDER BY month) gives the previous month.", "Growth = (revenue - prev) / prev * 100; filter to 2025 afterwards so January keeps its prior month."],
  "Filtering to 2025 inside the same query as LAG, which makes January's growth NULL.", ["window", "lag"], True),
 ("dedup", "easy", "The `monthly_kpis` table contains duplicated rows. Find the **(company_id, month) pairs that appear more than once**. Return `company_id`, `month`, `n`, ordered by company_id, month.",
  "SELECT company_id, month, COUNT(*) AS n FROM monthly_kpis GROUP BY company_id, month HAVING COUNT(*) > 1 ORDER BY company_id, month",
  "GROUP BY the business key and HAVING COUNT(*) > 1.",
  ["Decide the business key: company_id plus month.", "Group by it and count rows.", "HAVING COUNT(*) > 1 keeps only the duplicated keys."],
  "Using COUNT(DISTINCT ...) of every column, which hides duplicates.", ["dedup"], True),
 ("dedup", "medium", "The same person sometimes appears twice in `customers` under different ids (same `email`). Count the **number of distinct people** (distinct emails) and the number of **extra duplicate registrations**. Return one row: `total_rows`, `distinct_people`, `duplicates`.",
  "SELECT COUNT(*) AS total_rows, COUNT(DISTINCT email) AS distinct_people, COUNT(*) - COUNT(DISTINCT email) AS duplicates FROM customers",
  "COUNT(*) counts rows; COUNT(DISTINCT col) counts unique values.",
  ["COUNT(*) = all registrations.", "COUNT(DISTINCT email) = unique people.", "The difference is the number of duplicate registrations."],
  "Assuming customer_id uniqueness means person uniqueness.", ["dedup", "distinct"], False),
 ("dedup-window", "hard", "Keep **only the earliest registration per email** in `customers`. Using ROW_NUMBER, return the count of kept customers per `segment`: `segment`, `n_unique`, ordered by `segment`.",
  "WITH r AS (SELECT segment, ROW_NUMBER() OVER (PARTITION BY email ORDER BY signup_date, customer_id) AS rn FROM customers) SELECT segment, COUNT(*) AS n_unique FROM r WHERE rn = 1 GROUP BY segment ORDER BY segment",
  "PARTITION BY the natural key (email), ORDER BY signup_date so rn = 1 is the earliest.",
  ["Number rows within each email, earliest signup first (customer_id breaks ties).", "Keep rn = 1.", "Group the survivors by segment and count."],
  "Deleting by DISTINCT on all columns: the duplicates have different ids and signup dates, so DISTINCT removes nothing.", ["dedup", "row_number"], True),
 ("nulls", "medium", "Average **cash balance (cr, 2 decimals)** per company in 2026 using only months where cash is known, and also report how many 2026 rows had NULL cash. Return `company_id`, `avg_cash_cr`, `null_rows`, ordered by company_id. Only include companies with at least one NULL cash row in 2026; de-duplicate first.",
  "WITH k AS (SELECT DISTINCT company_id, month, cash_cr FROM monthly_kpis WHERE month LIKE '2026-%') SELECT company_id, ROUND(AVG(cash_cr), 2) AS avg_cash_cr, SUM(CASE WHEN cash_cr IS NULL THEN 1 ELSE 0 END) AS null_rows FROM k GROUP BY company_id HAVING SUM(CASE WHEN cash_cr IS NULL THEN 1 ELSE 0 END) >= 1 ORDER BY company_id",
  "Count NULLs with SUM(CASE WHEN col IS NULL THEN 1 ELSE 0 END); never compare to NULL with =.",
  ["Dedup and limit to 2026.", "AVG ignores NULL automatically.", "Count NULLs with a CASE expression and keep groups having at least one."],
  "Writing `cash_cr = NULL`, which is never true.", ["null", "case"], True),
 ("cohort", "hard", "**Retention by signup cohort.** Use all customers (no dedup needed). For customers who signed up in **January 2025 to March 2025**, return for each signup month `cohort` (YYYY-MM): `cohort_size` (customers) and `active_m1` (distinct customers with a Success transaction in the calendar month after signup month). Order by cohort.",
  "SELECT substr(c.signup_date, 1, 7) AS cohort, COUNT(DISTINCT c.customer_id) AS cohort_size, COUNT(DISTINCT CASE WHEN t.status = 'Success' AND substr(t.txn_date, 1, 7) = strftime('%Y-%m', c.signup_date, 'start of month', '+1 month') THEN c.customer_id END) AS active_m1 FROM customers c LEFT JOIN transactions t ON t.customer_id = c.customer_id WHERE c.signup_date >= '2025-01-01' AND c.signup_date < '2025-04-01' GROUP BY cohort ORDER BY cohort",
  "LEFT JOIN transactions so customers with no transactions still count in the cohort size; put the month test inside COUNT(DISTINCT CASE ...).",
  ["Cohort = month of signup_date (substr 1..7).", "LEFT JOIN transactions; month 1 = signup month plus one month (strftime with 'start of month', '+1 month').", "COUNT(DISTINCT CASE WHEN match THEN customer_id END) gives active customers; divide by cohort_size later for retention %."],
  "Using an INNER JOIN or a WHERE on transaction date, which silently shrinks the cohort size.", ["cohort", "retention"], True),
]

PANDAS_Q = [  # topic, diff, question, code, hint, steps, mistake, tags
 ("groupby", "easy", "DataFrames `portfolio_companies`, `monthly_kpis`, `customers`, `transactions`, `deals` are loaded (from the CSVs, plus `pd`). Set `result` to the **number of customers per segment** as a list of `[segment, count]` rows sorted by count descending then segment.",
  "g = customers.groupby('segment').size().reset_index(name='n').sort_values(['n', 'segment'], ascending=[False, True])\nresult = g.values.tolist()",
  "groupby + size, then sort_values with two keys.", ["Group customers by segment.", "size() counts rows per group; reset_index(name='n').", "Sort by n descending, segment ascending, convert to a list."],
  "Using count() on a column with NULLs, which skips them.", ["groupby"]),
 ("dedup", "medium", "`monthly_kpis` has duplicated rows. Set `result` to the **number of exact duplicate rows** (rows that repeat an earlier identical row).",
  "result = int(monthly_kpis.duplicated().sum())",
  "duplicated() marks every repeat after the first occurrence.", ["Call duplicated() on the DataFrame.", "Sum the booleans.", "Convert to int."],
  "Using nunique() on one column, which does not find whole-row duplicates.", ["dedup"]),
 ("merge", "medium", "Merge `transactions` with `customers` and `portfolio_companies`. Set `result` to the total **successful** `amount_inr` for the company named `Nimbus Pay`, after dropping exact duplicate transaction rows, rounded to 0 decimals (a number).",
  "t = transactions.drop_duplicates()\nt = t[t['status'] == 'Success']\nm = t.merge(customers[['customer_id', 'company_id']], on='customer_id').merge(portfolio_companies[['company_id', 'name']], on='company_id')\nresult = float(round(m.loc[m['name'] == 'Nimbus Pay', 'amount_inr'].sum(), 0))",
  "drop_duplicates first, then two merges on the keys.", ["Remove duplicate rows and keep Success only.", "Merge to customers then to companies on the id columns.", "Filter the company name and sum amount_inr (NaN is skipped)."],
  "Merging before dropping duplicates inflates the sum.", ["merge", "dedup"]),
 ("nulls", "easy", "Set `result` to the **share of `cash_cr` values that are missing** in `monthly_kpis`, as a percent rounded to 2 decimals (a number).",
  "result = float(round(monthly_kpis['cash_cr'].isna().mean() * 100, 2))",
  "isna().mean() gives the fraction of True values.", ["isna() flags missing values.", "mean() of booleans = fraction missing.", "Multiply by 100 and round."],
  "Using `== None`, which does not detect NaN.", ["nulls"]),
 ("time-series", "hard", "For company_id 1 in `monthly_kpis` (drop duplicates first), set `result` to the **3-month rolling average revenue** for `2026-06`, rounded to 2 decimals (a number).",
  "k = monthly_kpis[monthly_kpis['company_id'] == 1].drop_duplicates().sort_values('month')\nk['roll'] = k['revenue_cr'].rolling(3).mean()\nresult = float(round(k.loc[k['month'] == '2026-06', 'roll'].iloc[0], 2))",
  "Sort by month before rolling(3).mean().", ["Filter company 1, drop duplicates, sort by month.", "rolling(3).mean() averages the current and two previous rows.", "Read the value for 2026-06."],
  "Forgetting to sort, so the window mixes months.", ["rolling", "time-series"]),
]


def base(i, kind, topic, diff, q, hint, steps, mistake, tags):
    return dict(id=f"{'m8-sql-starter' if kind == 'sql' else 'm8-pandas-starter'}-p{i:02d}", module="m8", topic=topic, priority="P1", difficulty=diff,
                type=kind, question=q, hint=hint, solutionSteps=steps, commonMistake=mistake, interviewFrequency="high" if kind == "sql" else "medium",
                estimatedSeconds=240 if diff == "hard" else 150, tags=tags)


def main():
    os.makedirs(OUT, exist_ok=True)
    con = sqlite3.connect(f"file:{DB}?mode=ro", uri=True)
    sq = []
    for i, (topic, diff, q, sql, hint, steps, mistake, tags, om) in enumerate(SQLQ, 1):
        rows = [list(r) for r in con.execute(sql).fetchall()]
        assert rows, (i, "empty result")
        item = base(i, "sql", topic, diff, q, hint, steps, mistake, tags)
        item.update(answer=sql, expected=rows, orderMatters=om)
        sq.append(item)
    json.dump(dict(lesson="m8-sql-starter", module="m8", practice=sq, quiz=[]), open(os.path.join(OUT, "m8-sql-starter.json"), "w"), indent=1, ensure_ascii=False)
    dfs = {n: pd.read_csv(os.path.join(CSV, n + ".csv")) for n in ["portfolio_companies", "monthly_kpis", "customers", "transactions", "deals"]}
    pq = []
    for i, (topic, diff, q, code, hint, steps, mistake, tags) in enumerate(PANDAS_Q, 1):
        env = {"pd": pd, "np": np, **{k: v.copy() for k, v in dfs.items()}}
        exec(code, env)
        res = env["result"]
        if isinstance(res, np.generic): res = res.item()
        item = base(i, "pandas", topic, diff, q, hint, steps, mistake, tags)
        item.update(answer=code, expected=res)
        pq.append(item)
    json.dump(dict(lesson="m8-pandas-starter", module="m8", practice=pq, quiz=[]), open(os.path.join(OUT, "m8-pandas-starter.json"), "w"), indent=1, ensure_ascii=False)
    for it in sq + pq: print(it["id"], str(it["expected"])[:90])


if __name__ == "__main__":
    main()
