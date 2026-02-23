import os
import numpy as np
import matplotlib.pyplot as plt


def ensure_dir(path):
    os.makedirs(path, exist_ok=True)


def plot_convergence(results, out_dir):
    ensure_dir(out_dir)

    paths = results["paths"]
    bs = results["bs"]

    plt.figure(figsize=(8, 5))
    plt.plot(paths, results["mc_price"], label="MC")
    plt.plot(paths, results["anti_price"], label="Antithetic")
    plt.plot(paths, bs, "--", label="Black–Scholes")
    plt.xscale("log")
    plt.xlabel("Number of Paths (log scale)")
    plt.ylabel("Option Price")
    plt.title("Convergence of Monte Carlo Prices")
    plt.legend()
    plt.tight_layout()
    plt.savefig(os.path.join(out_dir, "convergence_prices.png"), dpi=150)
    plt.close()

    plt.figure(figsize=(8, 5))
    plt.plot(paths, results["mc_abs_err"], label="MC |Error|")
    plt.plot(paths, results["anti_abs_err"], label="Antithetic |Error|")
    plt.xscale("log")
    plt.yscale("log")
    plt.xlabel("Number of Paths (log scale)")
    plt.ylabel("Absolute Error (log scale)")
    plt.title("Convergence of Absolute Error")
    plt.legend()
    plt.tight_layout()
    plt.savefig(os.path.join(out_dir, "convergence_error.png"), dpi=150)
    plt.close()

    plt.figure(figsize=(8, 5))
    plt.plot(paths, results["mc_se"], label="MC Std Error")
    plt.plot(paths, results["anti_se"], label="Antithetic Std Error")
    plt.xscale("log")
    plt.yscale("log")
    plt.xlabel("Number of Paths (log scale)")
    plt.ylabel("Std Error (log scale)")
    plt.title("Standard Error vs Paths")
    plt.legend()
    plt.tight_layout()
    plt.savefig(os.path.join(out_dir, "std_error.png"), dpi=150)
    plt.close()

    plt.figure(figsize=(8, 5))
    plt.plot(paths, results["mc_time"], label="MC Runtime")
    plt.plot(paths, results["anti_time"], label="Antithetic Runtime")
    plt.xscale("log")
    plt.yscale("log")
    plt.xlabel("Number of Paths (log scale)")
    plt.ylabel("Runtime (seconds, log scale)")
    plt.title("Runtime vs Paths")
    plt.legend()
    plt.tight_layout()
    plt.savefig(os.path.join(out_dir, "runtime.png"), dpi=150)
    plt.close()


def format_summary_table(results):
    lines = []
    header = (
        "paths | bs_price | mc_price | mc_se | mc_abs_err | anti_price | anti_se | anti_abs_err"
    )
    lines.append(header)
    lines.append("-" * len(header))
    for i in range(len(results["paths"])):
        lines.append(
            f"{int(results['paths'][i]):>6d} | "
            f"{results['bs'][i]:>8.4f} | "
            f"{results['mc_price'][i]:>8.4f} | "
            f"{results['mc_se'][i]:>7.4f} | "
            f"{results['mc_abs_err'][i]:>10.4f} | "
            f"{results['anti_price'][i]:>10.4f} | "
            f"{results['anti_se'][i]:>7.4f} | "
            f"{results['anti_abs_err'][i]:>12.4f}"
        )
    return "\n".join(lines)
