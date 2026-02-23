import os
import sys
import numpy as np

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SRC = os.path.join(ROOT, "src")
if SRC not in sys.path:
    sys.path.insert(0, SRC)

from pricer.convergence import run_convergence_study
from pricer.utils import plot_convergence, format_summary_table


def main():
    # Base parameters
    spot = 100.0
    strike = 100.0
    rate = 0.05
    vol = 0.2
    maturity = 1.0
    option_type = "call"

    # Path counts for convergence study
    path_counts = np.array([2_000, 5_000, 10_000, 25_000, 50_000, 100_000, 250_000])

    results = run_convergence_study(
        spot=spot,
        strike=strike,
        rate=rate,
        vol=vol,
        maturity=maturity,
        option_type=option_type,
        path_counts=path_counts,
        seed=42,
    )

    print(format_summary_table(results))

    out_dir = os.path.join(os.path.dirname(__file__), "..", "artifacts")
    plot_convergence(results, out_dir)
    print(f"\nSaved plots to: {os.path.abspath(out_dir)}")


if __name__ == "__main__":
    main()
