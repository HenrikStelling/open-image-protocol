"""Unit tests for bench/reader_stats.py (run: ~/oip-venv/bin/python -m pytest bench/test_reader_stats.py -q)."""
import math, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from reader_stats import f_ppf, f_cdf, icc21, lin_ccc, bland_altman, cohen_kappa, percent_agreement, wilson

# Shrout and Fleiss (1979), table 2: six targets rated by four judges. Published: ICC(2,1) = 0.29.
SF = [[9, 2, 5, 8], [6, 1, 3, 2], [8, 4, 6, 8], [7, 1, 2, 6], [10, 5, 6, 9], [6, 2, 4, 7]]


def test_f_quantiles_against_tables():
    assert abs(f_ppf(0.95, 1, 10) - 4.9646) < 1e-3
    assert abs(f_ppf(0.975, 5, 10) - 4.2361) < 1e-3
    assert abs(f_ppf(0.975, 10, 5) - 6.6192) < 1e-3
    assert abs(f_cdf(f_ppf(0.9, 3.7, 12.2), 3.7, 12.2) - 0.9) < 1e-9   # real degrees of freedom


def test_icc21_shrout_fleiss():
    r = icc21(SF)
    assert abs(r["msr"] - 11.2417) < 1e-3 and abs(r["msc"] - 32.4861) < 1e-3 and abs(r["mse"] - 1.0194) < 1e-3
    assert abs(r["icc"] - 0.2898) < 1e-3
    assert abs(r["lower"] - 0.019) < 0.01 and abs(r["upper"] - 0.761) < 0.01


def test_icc21_two_raters_properties():
    x = [0.41, 0.45, 0.52, 0.48, 0.60, 0.39, 0.55]
    same = icc21([[v, v] for v in x])
    assert abs(same["icc"] - 1.0) < 1e-12 and same["lower"] is None
    shifted = icc21([[v, v + 0.05] for v in x])            # a constant offset lowers absolute agreement
    noisy = icc21([[v, v + e] for v, e in zip(x, [0.01, -0.01, 0.02, -0.02, 0.0, 0.01, -0.01])])
    assert shifted["icc"] < 1.0 and noisy["icc"] > shifted["icc"]
    assert noisy["lower"] < noisy["icc"] < noisy["upper"] <= 1.0


def test_lin_ccc_closed_form_for_an_offset():
    x = [1.0, 2.0, 3.0, 4.0, 5.0]; c = 1.0
    s2 = sum((v - 3.0) ** 2 for v in x) / len(x)
    r = lin_ccc(x, [v + c for v in x], boot=200)
    assert abs(r["ccc"] - 2 * s2 / (2 * s2 + c * c)) < 1e-12
    assert abs(lin_ccc(x, x, boot=50)["ccc"] - 1.0) < 1e-12
    assert r["lower"] <= r["ccc"] <= r["upper"]
    assert lin_ccc(x, [v + c for v in x], boot=200) == r    # fixed seed, reproducible


def test_bland_altman():
    r = bland_altman([1.0, 2.0, 3.0, 4.0], [0.0, 2.0, 2.0, 4.0])
    assert abs(r["mean_diff"] - 0.5) < 1e-12
    sd = math.sqrt(((0.5) ** 2 * 4) / 3)
    assert abs(r["sd"] - sd) < 1e-12 and abs(r["loa_high"] - (0.5 + 1.96 * sd)) < 1e-12


def test_kappa_defined_and_undefined():
    a = ["l", "l", "r", "r", "l", "r", "l", "l", "r", "r"]; b = ["l", "l", "r", "l", "l", "r", "l", "r", "r", "r"]
    k = cohen_kappa(a, b)
    assert abs(k["po"] - 0.8) < 1e-12 and abs(k["pe"] - 0.5) < 1e-12 and abs(k["kappa"] - 0.6) < 1e-12
    const = cohen_kappa(["l"] * 150, ["l"] * 150)          # the situation of blocks A and C
    assert const["kappa"] is None and const["po"] == 1.0 and const["pe"] == 1.0
    assert percent_agreement(["l"] * 150, ["l"] * 150) == dict(n=150, agree=150, share=1.0)


def test_wilson():
    lo, hi = wilson(150, 150)
    assert abs(lo - 0.9750) < 1e-3 and hi == 1.0
    lo, hi = wilson(5, 10)
    assert abs(lo - 0.2366) < 1e-3 and abs(hi - 0.7634) < 1e-3
