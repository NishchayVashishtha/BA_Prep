"""Aptitude / quant helpers: TSD, work, mixtures, P&L, combinatorics, statistics, probability."""
import math
from itertools import combinations as _comb

__all__ = ["avg_speed", "relative_speed", "combined_days", "alligation", "ncr", "npr", "factorial", "weighted_avg",
           "mean", "median", "mode", "successive_pct", "profit_pct", "markup_discount_sp", "markup", "discount_pct",
           "sp_from_profit", "cp_from_sp", "mp_from_discount", "tsd_time", "tsd_distance", "tsd_speed",
           "train_cross_time", "boat_speeds", "kmph_to_mps", "mps_to_kmph", "work_rate_days", "pipes_time",
           "variance", "stdev", "prob", "prob_union", "prob_cond", "bayes", "binom_pmf", "expected_value",
           "gcd", "lcm", "pct_of", "reverse_pct", "pct_points"]

gcd, lcm = math.gcd, math.lcm


def avg_speed(d_list, s_list):
    return sum(d_list) / sum(d / s for d, s in zip(d_list, s_list))


def relative_speed(s1, s2, same_dir):
    return abs(s1 - s2) if same_dir else s1 + s2


def combined_days(*days):
    return 1 / sum(1 / d for d in days)


def work_rate_days(total_work, *rates):
    return total_work / sum(rates)


def pipes_time(*times):
    """Fill time with pipes; use negative time for an outlet."""
    return 1 / sum(1 / t for t in times)


def alligation(c1, c2, cmean):
    """Ratio q1/q2 of ingredient 1 (price c1) to 2 (price c2) for mean price cmean."""
    return (c2 - cmean) / (cmean - c1)


def tsd_time(distance, speed):
    return distance / speed


def tsd_distance(speed, time):
    return speed * time


def tsd_speed(distance, time):
    return distance / time


def train_cross_time(len1, s1, len2=0, s2=0, same_dir=False):
    """Seconds if lengths in m and speeds in m/s. len2/s2 = 0 for a pole/man."""
    return (len1 + len2) / relative_speed(s1, s2, same_dir)


def boat_speeds(downstream, upstream):
    """Returns (still-water speed, stream speed)."""
    return ((downstream + upstream) / 2, (downstream - upstream) / 2)


def kmph_to_mps(v):
    return v * 5 / 18


def mps_to_kmph(v):
    return v * 18 / 5


def ncr(n, r):
    return math.comb(n, r)


def npr(n, r):
    return math.perm(n, r)


def factorial(n):
    return math.factorial(n)


def weighted_avg(values, weights):
    return sum(v * w for v, w in zip(values, weights)) / sum(weights)


def mean(xs):
    xs = list(xs)
    return sum(xs) / len(xs)


def median(xs):
    xs = sorted(xs)
    n = len(xs)
    return xs[n // 2] if n % 2 else (xs[n // 2 - 1] + xs[n // 2]) / 2


def mode(xs):
    xs = list(xs)
    best = max(xs.count(x) for x in xs)
    return next(x for x in xs if xs.count(x) == best)


def variance(xs, sample=False):
    xs = list(xs)
    m = mean(xs)
    return sum((x - m) ** 2 for x in xs) / (len(xs) - (1 if sample else 0))


def stdev(xs, sample=False):
    return math.sqrt(variance(xs, sample))


def successive_pct(*pcts):
    f = 1.0
    for p in pcts:
        f *= 1 + p / 100
    return (f - 1) * 100


def profit_pct(cp, sp):
    return (sp - cp) / cp * 100


def markup(cp, markup_pct):
    return cp * (1 + markup_pct / 100)


def discount_pct(mp, sp):
    return (mp - sp) / mp * 100


def markup_discount_sp(cp, markup_pct, discount_pct):
    return cp * (1 + markup_pct / 100) * (1 - discount_pct / 100)


def sp_from_profit(cp, profit_pct_):
    return cp * (1 + profit_pct_ / 100)


def cp_from_sp(sp, profit_pct_):
    return sp / (1 + profit_pct_ / 100)


def mp_from_discount(sp, discount_pct_):
    return sp / (1 - discount_pct_ / 100)


def pct_of(p, x):
    return p / 100 * x


def reverse_pct(final, change_pct):
    """Original value before a change of change_pct percent produced final."""
    return final / (1 + change_pct / 100)


def pct_points(old_pct, new_pct):
    return new_pct - old_pct


def prob(favourable, total):
    return favourable / total


def prob_union(pa, pb, pab=0):
    return pa + pb - pab


def prob_cond(pab, pb):
    return pab / pb


def bayes(p_b_given_a, p_a, p_b):
    return p_b_given_a * p_a / p_b


def binom_pmf(n, k, p):
    return math.comb(n, k) * p ** k * (1 - p) ** (n - k)


def expected_value(values, probs):
    return sum(v * p for v, p in zip(values, probs))
