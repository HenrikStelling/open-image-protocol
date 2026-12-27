"""Statistics for the reader study (reader protocol 1.0, section 6). Pure Python, no third-party imports.

icc21            ICC(2,1): two-way random effects, absolute agreement, single measurement, with confidence interval
                 (Shrout and Fleiss 1979; interval after McGraw and Wong 1996, ICC(A,1)).
lin_ccc          Lin's concordance correlation coefficient (Lin 1989), percentile bootstrap interval with a fixed seed.
bland_altman     mean difference and 95 percent limits of agreement.
cohen_kappa      Cohen's kappa for two raters; None when it is not defined (no variation in the answers).
percent_agreement, wilson
"""
from __future__ import annotations
import math, random
from collections import Counter


# ---- F distribution (needed for the ICC interval; the denominator degrees of freedom are not an integer) ----
def _betacf(a: float, b: float, x: float) -> float:
    """Continued fraction for the incomplete beta function (Lentz)."""
    tiny = 1e-300; qab = a + b; qap = a + 1.0; qam = a - 1.0
    c = 1.0; d = 1.0 - qab * x / qap
    d = tiny if abs(d) < tiny else d
    d = 1.0 / d; h = d
    for m in range(1, 400):
        m2 = 2 * m
        aa = m * (b - m) * x / ((qam + m2) * (a + m2))
        d = 1.0 + aa * d; d = tiny if abs(d) < tiny else d
        c = 1.0 + aa / c; c = tiny if abs(c) < tiny else c
        d = 1.0 / d; h *= d * c
        aa = -(a + m) * (qab + m) * x / ((a + m2) * (qap + m2))
        d = 1.0 + aa * d; d = tiny if abs(d) < tiny else d
        c = 1.0 + aa / c; c = tiny if abs(c) < tiny else c
        d = 1.0 / d; de = d * c; h *= de
        if abs(de - 1.0) < 1e-14:
            break
    return h


def betai(a: float, b: float, x: float) -> float:
    """Regularised incomplete beta function I_x(a, b)."""
    if x <= 0.0:
        return 0.0
    if x >= 1.0:
        return 1.0
    bt = math.exp(math.lgamma(a + b) - math.lgamma(a) - math.lgamma(b) + a * math.log(x) + b * math.log(1.0 - x))
    if x < (a + 1.0) / (a + b + 2.0):
        return bt * _betacf(a, b, x) / a
    return 1.0 - bt * _betacf(b, a, 1.0 - x) / b


def f_cdf(f: float, d1: float, d2: float) -> float:
    return 0.0 if f <= 0 else betai(d1 / 2.0, d2 / 2.0, d1 * f / (d1 * f + d2))


def f_ppf(p: float, d1: float, d2: float) -> float:
    """Quantile of the F distribution by bisection (degrees of freedom may be real numbers)."""
    lo, hi = 0.0, 1.0
    while f_cdf(hi, d1, d2) < p:
        hi *= 2.0
        if hi > 1e12:
            return math.inf
    for _ in range(200):
        mid = (lo + hi) / 2.0
        if f_cdf(mid, d1, d2) < p:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2.0


# ---- agreement of continuous measurements ----
def icc21(table: list[list[float]], alpha: float = 0.05) -> dict:
    """table: one row per subject, one column per rater, no missing values."""
    n = len(table); k = len(table[0])
    if n < 2 or k < 2 or any(len(r) != k for r in table):
        raise ValueError("need at least two subjects and two raters, complete table")
    grand = sum(sum(r) for r in table) / (n * k)
    rmeans = [sum(r) / k for r in table]; cmeans = [sum(r[j] for r in table) / n for j in range(k)]
    ssr = k * sum((m - grand) ** 2 for m in rmeans); ssc = n * sum((m - grand) ** 2 for m in cmeans)
    sst = sum((v - grand) ** 2 for r in table for v in r); sse = sst - ssr - ssc
    msr = ssr / (n - 1); msc = ssc / (k - 1); mse = sse / ((n - 1) * (k - 1))
    icc = (msr - mse) / (msr + (k - 1) * mse + k * (msc - mse) / n)
    out = dict(icc=icc, n=n, k=k, msr=msr, msc=msc, mse=mse, lower=None, upper=None)
    if icc < 1.0 and mse > 0:
        a = k * icc / (n * (1 - icc)); b = 1 + k * icc * (n - 1) / (n * (1 - icc))
        v = (a * msc + b * mse) ** 2 / ((a * msc) ** 2 / (k - 1) + (b * mse) ** 2 / ((n - 1) * (k - 1)))
        fl = f_ppf(1 - alpha / 2, n - 1, v); fu = f_ppf(1 - alpha / 2, v, n - 1)
        out["lower"] = n * (msr - fl * mse) / (fl * (k * msc + (k * n - k - n) * mse) + n * msr)
        out["upper"] = n * (fu * msr - mse) / (k * msc + (k * n - k - n) * mse + n * fu * msr)
    return out


def _ccc(x: list[float], y: list[float]) -> float:
    n = len(x); mx = sum(x) / n; my = sum(y) / n
    sxx = sum((v - mx) ** 2 for v in x) / n; syy = sum((v - my) ** 2 for v in y) / n
    sxy = sum((a - mx) * (b - my) for a, b in zip(x, y)) / n
    den = sxx + syy + (mx - my) ** 2
    return 2 * sxy / den if den > 0 else float("nan")


def lin_ccc(x: list[float], y: list[float], boot: int = 2000, seed: int = 20261220) -> dict:
    if len(x) != len(y) or len(x) < 3:
        raise ValueError("need two equally long series of at least three values")
    rng = random.Random(seed); n = len(x); bs = []
    for _ in range(boot):
        idx = [rng.randrange(n) for _ in range(n)]
        v = _ccc([x[i] for i in idx], [y[i] for i in idx])
        if not math.isnan(v):
            bs.append(v)
    bs.sort()
    lo = bs[int(0.025 * (len(bs) - 1))] if bs else None; hi = bs[int(math.ceil(0.975 * (len(bs) - 1)))] if bs else None
    return dict(ccc=_ccc(x, y), n=n, lower=lo, upper=hi, boot=boot, seed=seed)


def bland_altman(x: list[float], y: list[float]) -> dict:
    """Differences x - y."""
    d = [a - b for a, b in zip(x, y)]; n = len(d); m = sum(d) / n
    sd = math.sqrt(sum((v - m) ** 2 for v in d) / (n - 1)) if n > 1 else float("nan")
    return dict(n=n, mean_diff=m, sd=sd, loa_low=m - 1.96 * sd, loa_high=m + 1.96 * sd)


# ---- agreement of categorical answers ----
def percent_agreement(a: list, b: list) -> dict:
    n = len(a); same = sum(1 for u, v in zip(a, b) if u == v)
    return dict(n=n, agree=same, share=same / n if n else float("nan"))


def cohen_kappa(a: list, b: list) -> dict:
    """kappa is None when the expected agreement is 1 (each rater used one and the same category throughout)."""
    n = len(a)
    if n == 0 or n != len(b):
        raise ValueError("need two equally long, non-empty series")
    po = sum(1 for u, v in zip(a, b) if u == v) / n
    ca = Counter(a); cb = Counter(b)
    pe = sum(ca[c] * cb[c] for c in set(ca) | set(cb)) / (n * n)
    return dict(n=n, po=po, pe=pe, kappa=None if pe >= 1.0 else (po - pe) / (1 - pe), categories=sorted(map(str, set(ca) | set(cb))))


def wilson(k: int, n: int, z: float = 1.959963984540054) -> tuple[float, float]:
    if n == 0:
        return (float("nan"), float("nan"))
    p = k / n; den = 1 + z * z / n; c = (p + z * z / (2 * n)) / den
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return (max(0.0, c - h), min(1.0, c + h))
