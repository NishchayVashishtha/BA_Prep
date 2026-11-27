"""Known-answer tests. Run: .venv/bin/python scripts/solvers/test_solvers.py  (or pytest)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from solvers import *
import solvers


def close(a, b, tol=1e-6):
    assert abs(a - b) <= tol * max(1, abs(b)), f"{a} != {b}"


def test_basic_pct():
    close(pct(25, 200), 12.5); close(pct_change(80, 100), 25); close(pct_change(100, 80), -20)
    close(successive_pct(10, 10), 21); close(successive_pct(20, -20), -4)
    close(cagr(100, 161.05, 5), 0.10, 1e-4)


def test_interest():
    close(si(1000, 0.1, 3), 300); close(ci_amount(1000, 0.1, 2), 1210)
    close(ci_interest(1000, 0.1, 2), 210); close(ci_amount(1000, 0.12, 1, 2), 1123.6)
    close(effective_rate(0.12, 12), 0.126825, 1e-5)


def test_tvm():
    close(fv(0.1, 3, pv=1000), 1331); close(pv(0.1, 3, fv=1331), 1000)
    close(fv(0.1, 3, pmt=100), 331); close(fv(0.1, 3, pmt=100, when=1), 364.1)
    close(pv(0.1, 3, pmt=100), 248.6852, 1e-6)
    close(annuity_pv(100, 0.1, 3), 248.6852, 1e-6); close(annuity_fv(100, 0.1, 3), 331)
    close(pv_annuity_due(100, 0.1, 3), 273.5537, 1e-6)
    close(perpetuity_pv(10, 0.1), 100); close(perpetuity_pv(10, 0.1, 0.05), 200)
    # standard loan: 10 lakh, 1%/mo, 12 months -> 88,848.79
    close(pmt(0.01, 12, 1_000_000), 88848.79, 1e-6)
    sched = loan_schedule(1000, 0.1, 3)
    close(sched[-1][4], 0, 1e-6); close(sum(s[3] for s in sched), 1000)
    close(nper(0.01, 88848.79, 1_000_000), 12, 1e-5)


def test_appraisal():
    cfs = [-1000, 300, 400, 500, 600]
    close(npv(0.1, cfs), 388.4, 1e-3)  # manual: 272.727+330.579+375.657+409.808-1000
    r = irr(cfs); close(npv(r, cfs), 0, 1e-6); close(r, 0.2489, 1e-3)
    close(irr([-100, 110]), 0.10); close(irr([-100, 0, 121]), 0.10)
    close(payback([-1000, 300, 400, 500, 600]), 2.6)
    close(discounted_payback(0.1, [-1000, 600, 600, 600]), 1 + (1000 - 545.4545) / (600 / 1.21), 1e-4)
    close(profitability_index(0.1, cfs), 1.3884, 1e-3)
    close(xirr([-1000, 1100], ["2023-01-01", "2024-01-01"]), 0.10, 1e-6)
    # Excel doc example: MIRR
    close(mirr([-120000, 39000, 30000, 21000, 37000, 46000], 0.10, 0.12), 0.126094, 1e-4)


def test_valuation():
    close(capm(0.07, 1.2, 0.06), 0.142)
    close(wacc(600, 400, 0.14, 0.09, 0.25), 0.6 * 0.14 + 0.4 * 0.09 * 0.75)
    bu = unlever_beta(1.2, 0.5, 0.25); close(bu, 1.2 / 1.375); close(relever_beta(bu, 0.5, 0.25), 1.2)
    close(fcff(100, 0.25, 20, 30, 10), 55)
    close(fcfe(55, 10, 0.25, 5), 52.5); close(fcfe_from_ni(60, 20, 30, 10, 5), 45)
    close(tv_gordon(100, 0.1, 0.03), 103 / 0.07)
    close(tv_exit(50, 8), 400)
    close(pv_series(0.1, [110, 121]), 200)
    close(dcf_ev(0.1, [110, 121], 1210), 200 + 1000)
    close(equity_from_ev(1000, 300, 100, 20, 10), 770); close(ev_from_equity(770, 300, 100, 20, 10), 1000)
    close(implied_price(1000, 300, 100, 77, 30), 10)
    close(ddm_gordon(5, 0.12, 0.07), 107)


def test_ratios():
    close(current_ratio(200, 100), 2); close(quick_ratio(200, 80, 100), 1.2)
    close(debt_equity(50, 100), 0.5); close(interest_cover(90, 30), 3)
    close(gross_margin(100, 60), 0.4); close(roe(10, 100), 0.1)
    m, t, l, r = dupont(10, 100, 50, 25); close(m, 0.1); close(t, 2); close(l, 2); close(r, 0.4)
    close(dso(30, 365), 30); close(ccc(30, 40, 25), 45); close(dio(73, 365, 365), 73)
    close(sl_depreciation(100, 10, 5), 18); close(wdv_depreciation(100, 0.2, 2), 16)
    close(break_even_units(1000, 50, 30), 50); close(break_even_revenue(1000, 0.4), 2500)
    close(contribution_margin(50, 30), 20)
    close(ltv(1000, 0.5, 0.1), 5000); close(cac_payback_months(3000, 500, 0.6), 10)


def test_quant():
    close(avg_speed([100, 100], [50, 25]), 33.3333, 1e-4)
    close(relative_speed(60, 40, True), 20); close(relative_speed(60, 40, False), 100)
    close(combined_days(10, 15), 6); close(alligation(40, 60, 54), 0.3 / 0.7 * 1 if False else 6 / 14)
    close(ncr(5, 2), 10); close(npr(5, 2), 20); close(factorial(5), 120)
    close(weighted_avg([10, 20], [1, 3]), 17.5); close(mean([1, 2, 3, 4]), 2.5)
    close(median([3, 1, 2]), 2); close(median([4, 1, 2, 3]), 2.5); assert mode([1, 2, 2, 3]) == 2
    close(profit_pct(80, 100), 25); close(markup_discount_sp(100, 20, 10), 108)
    close(markup(100, 25), 125); close(discount_pct(200, 150), 25)
    close(boat_speeds(15, 9)[0], 12); close(boat_speeds(15, 9)[1], 3)
    close(train_cross_time(150, 15), 10); close(kmph_to_mps(72), 20)
    close(stdev([2, 4, 4, 4, 5, 5, 7, 9]), 2); close(binom_pmf(3, 2, 0.5), 0.375)
    close(bayes(0.9, 0.01, 0.1), 0.09); close(expected_value([1, 2], [0.5, 0.5]), 1.5)
    close(prob_union(0.5, 0.4, 0.2), 0.7)


def test_exports():
    ns = {}
    exec("from solvers import *", ns)
    import re
    text = open(os.path.join(os.path.dirname(__file__), "..", "..", "CLAUDE.md")).read()
    block = text.split("## Solvers")[1].split("## Quality")[0]
    names = set(re.findall(r"\b([a-z_][a-z0-9_]*)\(", block))
    missing = [n for n in names if n not in ns and n not in ("from", "max", "min")]
    assert not missing, missing
    assert "math" in ns


if __name__ == "__main__":
    n = 0
    for k, f in list(globals().items()):
        if k.startswith("test_"):
            f(); n += 1; print("ok", k)
    print(f"{n} test groups passed")
