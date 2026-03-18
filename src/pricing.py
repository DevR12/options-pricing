import numpy as np
from scipy.stats import norm


def black_scholes_price(S, K, T, r, sigma, option_type, config):
    pricing_config = config["pricing"]

    sigma_epsilon = pricing_config["sigma_epsilon"]

    if T <= 0:
        if option_type == "call":
            return max(S - K, 0)
        elif option_type == "put":
            return max(K - S, 0)
        else:
            raise ValueError("Invalid option type")

    if sigma <= sigma_epsilon:
        if option_type == "call":
            return max(S - K * np.exp(-r * T), 0)
        elif option_type == "put":
            return max(K * np.exp(-r * T) - S, 0)
        else:
            raise ValueError("Invalid option type")

    d1 = (np.log(S / K) + (r + 0.5 * sigma**2) * T) / (sigma * np.sqrt(T))
    d2 = d1 - sigma * np.sqrt(T)

    if option_type == "call":
        price = S * norm.cdf(d1) - K * np.exp(-r * T) * norm.cdf(d2)

    elif option_type == "put":
        price = K * np.exp(-r * T) * norm.cdf(-d2) - S * norm.cdf(-d1)

    else:
        raise ValueError("option_type must be 'call' or 'put'")

    return price


if __name__ == "__main__":
    raise RuntimeError("Run via main.py with config.json")