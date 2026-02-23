import os
import sys
import numpy as np

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SRC = os.path.join(ROOT, "src")
if SRC not in sys.path:
    sys.path.insert(0, SRC)

from pricer.convergence import run_convergence_study
from pricer.utils import plot_convergence, format_summary_table, ensure_dir


def parse_fred_excerpt(path):
    dates = []
    values = []
    with open(path, "r", encoding="utf-8") as f:
        text = f.read()

    tokens = text.split()
    for tok in tokens:
        if not tok.startswith("#"):
            continue
        tok = tok[1:]
        if "|" not in tok:
            continue
        date_str, val_str = tok.split("|", 1)
        if val_str == ".":
            continue
        try:
            val = float(val_str)
        except ValueError:
            continue
        dates.append(date_str)
        values.append(val)

    return dates, np.array(values, dtype=float)


def main():
    sp_path = os.path.join(ROOT, "data", "sp500_fred_recent.txt")
    rate_path = os.path.join(ROOT, "data", "dgs3mo_fred_recent.txt")

    sp_dates, sp_values = parse_fred_excerpt(sp_path)
    rate_dates, rate_values = parse_fred_excerpt(rate_path)

    if len(sp_values) < 260:
        raise RuntimeError("Not enough SP500 observations to compute 1Y volatility.")

    # Use the most recent 252 trading days for volatility estimation
    last_vals = sp_values[-252:]
    last_dates = sp_dates[-252:]

    log_returns = np.diff(np.log(last_vals))
    vol_daily = log_returns.std(ddof=1)
    vol_annual = vol_daily * np.sqrt(252.0)

    # Latest levels for pricing
    spot = float(last_vals[-1])
    strike = spot  # ATM
    maturity = 30.0 / 365.0
    rate = float(rate_values[-1]) / 100.0
    option_type = "call"

    path_counts = np.array([2_000, 5_000, 10_000, 25_000, 50_000, 100_000, 250_000])

    results = run_convergence_study(
        spot=spot,
        strike=strike,
        rate=rate,
        vol=vol_annual,
        maturity=maturity,
        option_type=option_type,
        path_counts=path_counts,
        seed=42,
    )

    print("Real-data parameterization:")
    print(f"  Spot (S0): {spot:.2f}")
    print(f"  Strike (K): {strike:.2f}")
    print(f"  Maturity (T): {maturity:.4f} years (~30 days)")
    print(f"  Vol (annualized): {vol_annual:.4f}")
    print(f"  Risk-free rate (3M): {rate:.4f}")
    print(f"  Vol sample window: {last_dates[0]} to {last_dates[-1]}")
    print()
    print(format_summary_table(results))

    out_dir = os.path.join(ROOT, "artifacts", "real_data")
    plot_convergence(results, out_dir)

    ensure_dir(out_dir)
    interp_path = os.path.join(out_dir, "interpretation.txt")
    with open(interp_path, "w", encoding="utf-8") as f:
        f.write("Real-Data Monte Carlo Option Pricing Summary\n")
        f.write("------------------------------------------------\n")
        f.write(f"Spot (S0): {spot:.2f}\n")
        f.write(f"Strike (K): {strike:.2f} (ATM)\n")
        f.write(f"Maturity (T): {maturity:.4f} years (~30 days)\n")
        f.write(f"Annualized Vol (252d): {vol_annual:.4f}\n")
        f.write(f"Risk-free rate (DGS3MO): {rate:.4f}\n")
        f.write(f"Vol window: {last_dates[0]} to {last_dates[-1]}\n\n")
        f.write("Convergence behavior:\n")
        f.write("- Monte Carlo estimates approach the Black–Scholes price as paths grow.\n")
        f.write("- Standard error scales roughly as 1/sqrt(N).\n")
        f.write("- Antithetic variates typically reduce variance for similar runtime.\n")

    print(f"\nSaved plots to: {os.path.abspath(out_dir)}")
    print(f"Saved interpretation to: {os.path.abspath(interp_path)}")


if __name__ == "__main__":
    main()
