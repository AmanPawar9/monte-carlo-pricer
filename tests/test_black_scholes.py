import os
import sys
import numpy as np

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SRC = os.path.join(ROOT, "src")
if SRC not in sys.path:
    sys.path.insert(0, SRC)

from pricer.black_scholes import bs_price


def test_bs_price_put_call_parity():
    spot = 100.0
    strike = 100.0
    rate = 0.05
    vol = 0.2
    maturity = 1.0

    call = bs_price(spot, strike, rate, vol, maturity, "call")
    put = bs_price(spot, strike, rate, vol, maturity, "put")

    parity = call - put
    rhs = spot - strike * np.exp(-rate * maturity)

    assert abs(parity - rhs) < 1e-8
