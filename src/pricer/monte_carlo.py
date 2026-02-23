import numpy as np


def _payoff(spot_t, strike, option_type):
    if option_type == "call":
        return np.maximum(spot_t - strike, 0.0)
    if option_type == "put":
        return np.maximum(strike - spot_t, 0.0)
    raise ValueError("option_type must be 'call' or 'put'")


def mc_price(
    spot,
    strike,
    rate,
    vol,
    maturity,
    n_paths,
    option_type="call",
    rng=None,
):
    """
    Vectorized Monte Carlo pricing for European options.
    Returns (price, std_error).
    """
    if rng is None:
        rng = np.random.default_rng()

    spot = float(spot)
    strike = float(strike)
    rate = float(rate)
    vol = float(vol)
    maturity = float(maturity)
    n_paths = int(n_paths)

    if maturity <= 0:
        payoff = _payoff(spot, strike, option_type)
        return payoff, 0.0

    z = rng.standard_normal(n_paths)
    drift = (rate - 0.5 * vol * vol) * maturity
    diffusion = vol * np.sqrt(maturity) * z
    spot_t = spot * np.exp(drift + diffusion)
    payoff = _payoff(spot_t, strike, option_type)
    disc_payoff = np.exp(-rate * maturity) * payoff

    price = disc_payoff.mean()
    std_error = disc_payoff.std(ddof=1) / np.sqrt(n_paths)
    return price, std_error


def mc_price_antithetic(
    spot,
    strike,
    rate,
    vol,
    maturity,
    n_paths,
    option_type="call",
    rng=None,
):
    """
    Monte Carlo with antithetic variates.
    Uses pairs of (z, -z). n_paths is total paths; will round up to even.
    Returns (price, std_error).
    """
    if rng is None:
        rng = np.random.default_rng()

    spot = float(spot)
    strike = float(strike)
    rate = float(rate)
    vol = float(vol)
    maturity = float(maturity)
    n_paths = int(n_paths)

    if maturity <= 0:
        payoff = _payoff(spot, strike, option_type)
        return payoff, 0.0

    if n_paths % 2 == 1:
        n_paths += 1

    half = n_paths // 2
    z = rng.standard_normal(half)
    z_all = np.concatenate([z, -z])

    drift = (rate - 0.5 * vol * vol) * maturity
    diffusion = vol * np.sqrt(maturity) * z_all
    spot_t = spot * np.exp(drift + diffusion)
    payoff = _payoff(spot_t, strike, option_type)
    disc_payoff = np.exp(-rate * maturity) * payoff

    price = disc_payoff.mean()
    std_error = disc_payoff.std(ddof=1) / np.sqrt(n_paths)
    return price, std_error
