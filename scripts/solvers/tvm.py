"""Time value of money and investment appraisal. Rates are decimals; cash flow lists start at t=0."""
import math
from datetime import date

__all__ = ["pct", "pct_change", "cagr", "si", "ci_amount", "ci_interest", "effective_rate", "fv", "pv", "pmt",
           "annuity_pv", "annuity_fv", "pv_annuity_due", "perpetuity_pv", "npv", "irr", "xirr", "mirr", "payback",
           "discounted_payback", "profitability_index", "loan_schedule", "emi", "rule_of_72", "nper"]


def pct(part, whole):
    return part / whole * 100


def pct_change(old, new):
    return (new - old) / abs(old) * 100


def cagr(begin, end, years):
    return (end / begin) ** (1 / years) - 1


def si(p, r, t):
    return p * r * t


def ci_amount(p, r, t, n=1):
    return p * (1 + r / n) ** (n * t)


def ci_interest(p, r, t, n=1):
    return ci_amount(p, r, t, n) - p


def effective_rate(nominal, n):
    return (1 + nominal / n) ** n - 1


def _af(rate, n, when=0):
    """Annuity factor (PV of 1 per period for n periods); when=1 => annuity due."""
    if rate == 0:
        return n * 1.0
    f = (1 - (1 + rate) ** -n) / rate
    return f * (1 + rate) if when else f


def fv(rate, n, pv=0, pmt=0, when=0):
    """Future value, positive-sign convention: pv*(1+r)^n + pmt*FV-annuity-factor. when=1 => payments at start."""
    g = (1 + rate) ** n
    if rate == 0:
        return pv + pmt * n
    a = (g - 1) / rate * ((1 + rate) if when else 1)
    return pv * g + pmt * a


def pv(rate, n, fv=0, pmt=0, when=0):
    """Present value, positive-sign convention."""
    return fv / (1 + rate) ** n + pmt * _af(rate, n, when)


def pmt(rate, n, pv, fv=0):
    """Level end-of-period payment that amortises pv (and leaves fv outstanding at n)."""
    return (pv - fv / (1 + rate) ** n) / _af(rate, n)


emi = pmt


def nper(rate, pmt_, pv_):
    """Periods to repay pv_ with level end-period payment pmt_."""
    return -math.log(1 - pv_ * rate / pmt_) / math.log(1 + rate)


def annuity_pv(pmt, rate, n):
    return pmt * _af(rate, n)


def pv_annuity_due(pmt, rate, n):
    return pmt * _af(rate, n, 1)


def annuity_fv(pmt, rate, n):
    return pmt * (((1 + rate) ** n - 1) / rate if rate else n)


def perpetuity_pv(cf, r, g=0):
    return cf / (r - g)


def rule_of_72(rate_pct):
    return 72 / rate_pct


def npv(rate, cfs):
    return sum(cf / (1 + rate) ** t for t, cf in enumerate(cfs))


def irr(cfs):
    from scipy.optimize import brentq
    f = lambda r: npv(r, cfs)
    lo, hi = -0.99, 10.0
    # scan for a sign change to bracket the root nearest zero
    grid = [-0.99, -0.9, -0.5, -0.2, -0.05, 0.0, 0.05, 0.1, 0.2, 0.4, 0.8, 1.5, 3, 6, 10]
    prev = grid[0]
    for g in grid[1:]:
        if f(prev) == 0:
            return prev
        if f(prev) * f(g) < 0:
            return brentq(f, prev, g, xtol=1e-14)
        prev = g
    raise ValueError("IRR not found")


def _d(x):
    return x if isinstance(x, date) else date.fromisoformat(x)


def xirr(cfs, dates_iso):
    from scipy.optimize import brentq
    ds = [_d(x) for x in dates_iso]
    f = lambda r: sum(c / (1 + r) ** ((d - ds[0]).days / 365) for c, d in zip(cfs, ds))
    return brentq(f, -0.99, 100, xtol=1e-14)


def mirr(cfs, finance_rate, reinvest_rate):
    n = len(cfs) - 1
    pos = sum(c * (1 + reinvest_rate) ** (n - t) for t, c in enumerate(cfs) if c > 0)
    neg = sum(c / (1 + finance_rate) ** t for t, c in enumerate(cfs) if c < 0)
    return (pos / -neg) ** (1 / n) - 1


def payback(cfs):
    """Years to recover the initial outlay, linear interpolation within the year; None if never."""
    cum = 0.0
    for t, c in enumerate(cfs):
        prev = cum
        cum += c
        if t > 0 and cum >= 0 > prev:
            return (t - 1) + (-prev) / c
    return None


def discounted_payback(rate, cfs):
    cum = 0.0
    for t, c in enumerate(cfs):
        d = c / (1 + rate) ** t
        prev = cum
        cum += d
        if t > 0 and cum >= 0 > prev:
            return (t - 1) + (-prev) / d
    return None


def profitability_index(rate, cfs):
    return npv(rate, [0] + list(cfs[1:])) / -cfs[0]


def loan_schedule(principal, rate, n):
    """Level-payment loan. Returns list of (period, payment, interest, principal_paid, closing_balance)."""
    p = pmt(rate, n, principal)
    bal, out = principal, []
    for k in range(1, n + 1):
        i = bal * rate
        pr = p - i
        bal -= pr
        out.append((k, p, i, pr, max(bal, 0.0) if abs(bal) > 1e-9 else 0.0))
    return out
