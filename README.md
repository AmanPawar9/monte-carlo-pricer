# Monte Carlo Option Pricer & Convergence Analysis

Self-study project implementing Black–Scholes closed-form pricing and vectorized Monte Carlo estimates for European options. Includes convergence analysis, variance scaling, and antithetic variates to explore bias-variance-runtime tradeoffs.

## Features
- Black–Scholes closed-form pricing for European calls/puts
- Vectorized Monte Carlo pricing for European calls/puts
- Antithetic variates variance reduction
- Convergence analysis vs. number of paths
- Runtime and variance profiling

## Quickstart (Synthetic Parameters)
```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python scripts/run_analysis.py
```

Outputs:
- Printed summary tables (price, std error, runtime)
- Convergence and variance scaling plots saved to `artifacts/`

## Real Data Run (FRED SP500 + 3M Treasury)
This project includes a small excerpt of recent SP500 levels and DGS3MO rates in `data/`.
The script below estimates volatility from the most recent 252 trading days, uses the latest
SP500 level as spot, sets an ATM strike, and uses the latest 3M Treasury rate as the risk-free rate.

```bash
python scripts/run_real_data.py
```

Outputs:
- Plots saved to `artifacts/real_data/`
- Interpretation summary saved to `artifacts/real_data/interpretation.txt`

## Project Structure
```
monte_carlo_pricer/
  src/
    pricer/
      __init__.py
      black_scholes.py
      monte_carlo.py
      convergence.py
      utils.py
  scripts/
    run_analysis.py
    run_real_data.py
  tests/
    test_black_scholes.py
    test_monte_carlo.py
  requirements.txt
```

## Notes
- Monte Carlo standard error should scale ~ O(1/sqrt(N)).
- Antithetic variates reduce variance without biasing the estimator.
