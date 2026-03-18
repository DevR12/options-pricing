import numpy as np
from scipy.optimize import brentq
from scipy.stats import norm

from src.pricing import black_scholes_price


def vega(S, K, T, r, sigma):
    if T <= 0:
        return 0.0

    d1 = (np.log(S / K) + (r + 0.5 * sigma**2) * T) / (sigma * np.sqrt(T))
    return S * norm.pdf(d1) * np.sqrt(T)


def implied_volatility(
    market_price,
    S,
    K,
    T,
    r,
    config,
    option_type="call"
):
    solver_config = config["implied_vol_solver"]

    tol = solver_config["tolerance"]
    max_iter = solver_config["max_iterations"]
    sigma_min = solver_config["sigma_bounds"]["min"]
    sigma_max = solver_config["sigma_bounds"]["max"]
    vega_tol = solver_config["vega_tolerance"]

    if market_price <= 0:
        raise ValueError("Market price must be positive")

    if option_type == "call":
        intrinsic = max(S - K * np.exp(-r * T), 0)
    elif option_type == "put":
        intrinsic = max(K * np.exp(-r * T) - S, 0)
    else:
        raise ValueError("Invalid option type")

    if market_price < intrinsic:
        raise ValueError("Market price below intrinsic value")

    def objective(sigma):
        return black_scholes_price(S, K, T, r, sigma, option_type, config) - market_price

    try:
        implied_vol = brentq(
            objective,
            sigma_min,
            sigma_max,
            xtol=tol,
            maxiter=max_iter
        )
    except ValueError:
        return None

    sigma = implied_vol

    for _ in range(max_iter):
        price = black_scholes_price(S, K, T, r, sigma, option_type, config)
        diff = price - market_price

        if abs(diff) < tol:
            break

        v = vega(S, K, T, r, sigma)

        if v < vega_tol:
            break

        sigma = sigma - diff / v

        if sigma <= sigma_min:
            sigma = sigma_min

    return sigma


if __name__ == "__main__":
    raise RuntimeError("Run via main.py with config.json")