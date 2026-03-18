import json

from src.data import generate_option_chain
from src.implied_vol import implied_volatility
from src.scenario import run_scenarios
from notebooks.volatility_smile import plot_volatility_smile


def load_config(config_path):
    with open(config_path, "r") as f:
        return json.load(f)


def compute_implied_vols(df, config):
    implied_vols = []

    S = config["S"]
    T = config["T"]
    r = config["r"]
    option_type = config["option_type"]

    for _, row in df.iterrows():
        K = row["strike"]
        market_price = row["market_price"]

        try:
            iv = implied_volatility(
                market_price,
                S,
                K,
                T,
                r,
                config,
                option_type
            )
        except Exception:
            iv = None

        implied_vols.append(iv)

    df["implied_vol"] = implied_vols
    return df


def run_pipeline(config):
    print("Generating synthetic option chain...")
    df = generate_option_chain(config)

    print("Computing implied volatilities...")
    df = compute_implied_vols(df, config)

    print(df.head())

    print("Plotting volatility smile...")
    plot_volatility_smile(df, config)

    print("\nRunning scenario analysis...")
    scenario_df = run_scenarios(config)

    print(scenario_df)


if __name__ == "__main__":
    config = load_config("config.json")
    run_pipeline(config)