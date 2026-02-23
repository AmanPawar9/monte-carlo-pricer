import numpy as np
from scipy.stats import norm


def bs_price(spot, strike, rate, vol, maturity, option_type="call"):
    """
    Black–Scholes closed-form price for European options.

    option_type: "call" or "put"
    """
    spot = np.asarray(spot, dtype=float)
    strike = np.asarray(strike, dtype=float)
    rate = float(rate)
    vol = float(vol)
    maturity = float(maturity)

    if maturity <= 0:
        payoff = np.maximum(spot - strike, 0.0)
        if option_type == "put":
            payoff = np.maximum(strike - spot, 0.0)
        return payoff

    if vol <= 0:
        forward = spot * np.exp(rate * maturity)
        intrinsic = np.maximum(forward - strike, 0.0)
        if option_type == "put":
            intrinsic = np.maximum(strike - forward, 0.0)
        return np.exp(-rate * maturity) * intrinsic

    sqrt_t = np.sqrt(maturity)
    d1 = (np.log(spot / strike) + (rate + 0.5 * vol * vol) * maturity) / (vol * sqrt_t)
    d2 = d1 - vol * sqrt_t

    if option_type == "call":
        price = spot * norm.cdf(d1) - strike * np.exp(-rate * maturity) * norm.cdf(d2)
    elif option_type == "put":
        price = strike * np.exp(-rate * maturity) * norm.cdf(-d2) - spot * norm.cdf(-d1)
    else:
        raise ValueError("option_type must be 'call' or 'put'")

    return price
