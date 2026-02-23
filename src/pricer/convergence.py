import time
import numpy as np

from .black_scholes import bs_price
from .monte_carlo import mc_price, mc_price_antithetic


def run_convergence_study(
    spot,
    strike,
    rate,
    vol,
    maturity,
    option_type,
    path_counts,
    seed=1234,
):
    """
    Run convergence study for plain MC and antithetic variates.
    Returns a dict with results arrays.
    """
    rng = np.random.default_rng(seed)
    bs = bs_price(spot, strike, rate, vol, maturity, option_type)

    results = {
        "paths": [],
        "bs": [],
        "mc_price": [],
        "mc_se": [],
        "mc_time": [],
        "anti_price": [],
        "anti_se": [],
        "anti_time": [],
        "mc_abs_err": [],
        "anti_abs_err": [],
    }

    for n in path_counts:
        t0 = time.perf_counter()
        price, se = mc_price(
            spot, strike, rate, vol, maturity, n, option_type, rng=rng
        )
        t1 = time.perf_counter()
        price_a, se_a = mc_price_antithetic(
            spot, strike, rate, vol, maturity, n, option_type, rng=rng
        )
        t2 = time.perf_counter()

        results["paths"].append(n)
        results["bs"].append(bs)
        results["mc_price"].append(price)
        results["mc_se"].append(se)
        results["mc_time"].append(t1 - t0)
        results["anti_price"].append(price_a)
        results["anti_se"].append(se_a)
        results["anti_time"].append(t2 - t1)
        results["mc_abs_err"].append(abs(price - bs))
        results["anti_abs_err"].append(abs(price_a - bs))

    for k in results:
        results[k] = np.array(results[k])

    return results
