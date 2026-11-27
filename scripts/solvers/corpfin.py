"""Corporate finance, valuation, ratios, accounting helpers."""
__all__ = ["capm", "wacc", "unlever_beta", "relever_beta", "fcff", "fcfe", "fcfe_from_ni", "tv_gordon", "tv_exit",
           "pv_series", "dcf_ev", "equity_from_ev", "ev_from_equity", "current_ratio", "quick_ratio", "debt_equity",
           "interest_cover", "gross_margin", "ebitda_margin", "net_margin", "roe", "roa", "roce", "asset_turnover",
           "dupont", "dso", "dio", "dpo", "ccc", "sl_depreciation", "wdv_depreciation", "break_even_units",
           "break_even_revenue", "contribution_margin", "ltv", "cac_payback_months", "multiple", "implied_price",
           "eps", "pe_ratio", "payout_ratio", "retention_growth", "ddm_gordon", "operating_leverage", "peg"]


def capm(rf, beta, mrp):
    return rf + beta * mrp


def wacc(e, d, re, rd, tax):
    v = e + d
    return e / v * re + d / v * rd * (1 - tax)


def unlever_beta(bl, d_e, tax):
    return bl / (1 + (1 - tax) * d_e)


def relever_beta(bu, d_e, tax):
    return bu * (1 + (1 - tax) * d_e)


def fcff(ebit, tax_rate, da, capex, delta_nwc):
    return ebit * (1 - tax_rate) + da - capex - delta_nwc


def fcfe(fcff, interest, tax_rate, net_borrowing):
    return fcff - interest * (1 - tax_rate) + net_borrowing


def fcfe_from_ni(ni, da, capex, delta_nwc, net_borrowing):
    return ni + da - capex - delta_nwc + net_borrowing


def tv_gordon(fcf_last, r, g):
    return fcf_last * (1 + g) / (r - g)


def tv_exit(metric, multiple):
    return metric * multiple


def pv_series(rate, flows_t1_onwards):
    return sum(f / (1 + rate) ** (t + 1) for t, f in enumerate(flows_t1_onwards))


def dcf_ev(rate, fcfs_t1_onwards, tv):
    return pv_series(rate, fcfs_t1_onwards) + tv / (1 + rate) ** len(fcfs_t1_onwards)


def equity_from_ev(ev, debt, cash, minorities=0, preferred=0):
    return ev - debt + cash - minorities - preferred


def ev_from_equity(mcap, debt, cash, minorities=0, preferred=0):
    return mcap + debt - cash + minorities + preferred


def multiple(value, metric):
    return value / metric


def implied_price(ev, debt, cash, shares, minorities=0, preferred=0):
    return equity_from_ev(ev, debt, cash, minorities, preferred) / shares


def eps(ni, shares):
    return ni / shares


def pe_ratio(price, eps_):
    return price / eps_


def payout_ratio(dividends, ni):
    return dividends / ni


def retention_growth(roe_, payout):
    """Sustainable growth g = ROE x retention (decimals)."""
    return roe_ * (1 - payout)


def ddm_gordon(d0, re, g):
    return d0 * (1 + g) / (re - g)


def peg(pe, growth_pct):
    return pe / growth_pct


def current_ratio(ca, cl):
    return ca / cl


def quick_ratio(ca, inventory, cl):
    return (ca - inventory) / cl


def debt_equity(d, e):
    return d / e


def interest_cover(ebit, interest):
    return ebit / interest


def gross_margin(rev, cogs):
    return (rev - cogs) / rev


def ebitda_margin(ebitda, rev):
    return ebitda / rev


def net_margin(ni, rev):
    return ni / rev


def roe(ni, eq):
    return ni / eq


def roa(ni, assets):
    return ni / assets


def roce(ebit, capital_employed):
    return ebit / capital_employed


def asset_turnover(rev, assets):
    return rev / assets


def dupont(ni, rev, assets, equity):
    m, t, l = ni / rev, rev / assets, assets / equity
    return (m, t, l, m * t * l)


def dso(ar, revenue, days=365):
    return ar / revenue * days


def dio(inv, cogs, days=365):
    return inv / cogs * days


def dpo(ap, cogs, days=365):
    return ap / cogs * days


def ccc(dso, dio, dpo):
    return dso + dio - dpo


def sl_depreciation(cost, salvage, life):
    return (cost - salvage) / life


def wdv_depreciation(cost, rate, year):
    return cost * (1 - rate) ** (year - 1) * rate


def break_even_units(fixed, price, var_cost):
    return fixed / (price - var_cost)


def break_even_revenue(fixed, cm_ratio):
    return fixed / cm_ratio


def contribution_margin(price, var_cost):
    return price - var_cost


def operating_leverage(contribution, ebit):
    return contribution / ebit


def ltv(arpu, gross_margin, churn):
    return arpu * gross_margin / churn


def cac_payback_months(cac, arpu_monthly, gross_margin):
    return cac / (arpu_monthly * gross_margin)
