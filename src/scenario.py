import numpy as np
import pandas as pd

from src.pricing import black_scholes_price


def run_scenarios(config):
    S = config["S"]
    T = config["T"]
    r = config["r"]
    option_type = config["option_type"]

    scenario_config = config["scenario"]
    solver_config = config["implied_vol_solver"]

    K = scenario_config["K"]
    sigma = scenario_config["sigma"]

    sigma_min = solver_config["sigma_bounds"]["min"]
    time_min = scenario_config["time_min"]

    scenarios = []

    for shock in scenario_config["vol_shocks"]:
        new_sigma = max(sigma + shock, sigma_min)

        price = black_scholes_price(S, K, T, r, new_sigma, option_type, config)

        scenarios.append({
            "type": "volatility",
            "shock": shock,
            "new_sigma": new_sigma,
            "price": price
        })

    for shock in scenario_config["time_shocks"]:
        new_T = max(T + shock, time_min)

        price = black_scholes_price(S, K, new_T, r, sigma, option_type, config)

        scenarios.append({
            "type": "time",
            "shock": shock,
            "new_T": new_T,
            "price": price
        })

    for shock in scenario_config["rate_shocks"]:
        new_r = r + shock

        price = black_scholes_price(S, K, T, new_r, sigma, option_type, config)

        scenarios.append({
            "type": "interest_rate",
            "shock": shock,
            "new_r": new_r,
            "price": price
        })

    df = pd.DataFrame(scenarios)
    return df


if __name__ == "__main__":
    raise RuntimeError("Run via main.py with config.json")