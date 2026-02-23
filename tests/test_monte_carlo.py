import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SRC = os.path.join(ROOT, "src")
if SRC not in sys.path:
    sys.path.insert(0, SRC)

from pricer.black_scholes import bs_price
from pricer.monte_carlo import mc_price, mc_price_antithetic


def test_mc_price_close_to_bs():
    spot = 100.0
    strike = 100.0
    rate = 0.05
    vol = 0.2
    maturity = 1.0
    option_type = "call"

    bs = bs_price(spot, strike, rate, vol, maturity, option_type)

    price, se = mc_price(
        spot, strike, rate, vol, maturity, 200_000, option_type
    )
    assert abs(price - bs) < 5.0 * se


def test_mc_antithetic_not_worse_variance():
    spot = 100.0
    strike = 100.0
    rate = 0.05
    vol = 0.2
    maturity = 1.0
    option_type = "call"

    _, se_plain = mc_price(
        spot, strike, rate, vol, maturity, 100_000, option_type
    )
    _, se_anti = mc_price_antithetic(
        spot, strike, rate, vol, maturity, 100_000, option_type
    )
    assert se_anti <= se_plain * 1.1
