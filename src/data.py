import numpy as np
import pandas as pd

from src.pricing import black_scholes_price


def volatility_smile_function(K, S0, smile_config):
    base_vol = smile_config["base_vol"]
    curvature = smile_config["curvature"]

    return base_vol + curvature * ((K / S0 - 1) ** 2)


def generate_option_chain(config):
    S0 = config["S"]
    r = config["r"]
    T = config["T"]
    option_type = config["option_type"]
    num_strikes = config["num_strikes"]

    strike_min = config["strike_range"]["min"]
    strike_max = config["strike_range"]["max"]

    smile_config = config["volatility_smile"]

    strikes = np.linspace(strike_min * S0, strike_max * S0, num_strikes)

    data = []

    for K in strikes:
        sigma = volatility_smile_function(K, S0, smile_config)

        price = black_scholes_price(
            S=S0,
            K=K,
            T=T,
            r=r,
            sigma=sigma,
            option_type=option_type,
            config=config
        )

        data.append({
            "strike": K,
            "market_price": price,
            "true_vol": sigma
        })

    df = pd.DataFrame(data)

    return df


if __name__ == "__main__":
    raise RuntimeError("Run via main.py with config.json")