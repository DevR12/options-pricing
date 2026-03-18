# Option Pricing & Volatility Analysis Engine

A system for pricing options, computing implied volatility, and analyzing sensitivity to key risk factors using the Black–Scholes model.

---

## Overview

This project implements an end-to-end pipeline for:

* Pricing options using the Black–Scholes model
* Recovering implied volatility via numerical root-finding
* Generating synthetic option market data with a volatility smile
* Analyzing sensitivity to volatility, time, and interest rate changes

All parameters are added via a config file.

---

## Key Concepts

* Black–Scholes Model: Theoretical option pricing under log-normal price assumptions
* Implied Volatility: Volatility inferred from observed market prices
* Volatility Smile: Variation of implied volatility across strike prices
* Scenario Analysis: Sensitivity of option prices to changes in key inputs

---

## Architecture

```
options-pricing/
│
├── main.py
├── config.json             #Input Configurations
├── requirements.txt
├── README.md
├── .gitignore
|
│
├── src/
│ ├── pricing.py            # Black–Scholes pricing model
│ ├── implied_vol.py        # Implied volatility solver
│ ├── data.py               # Synthetic option chain generator
│ ├── scenario.py           # Scenario-based risk analysis
│ 
```

---

## How It Works

### 1. Synthetic Market Generation

* Generates options across a configurable range of strike prices
* Applies a configurable volatility smile function
* Computes option prices using the Black–Scholes model

### 2. Implied Volatility Recovery

* Solves for volatility using:

```
BS(sigma) = market_price
```

* Uses Brent’s method for robustness
* Applies Newton–Raphson refinement for faster convergence
* Fully configurable solver parameters

### 3. Volatility Smile Analysis

* Computes implied volatility across strikes
* Plots implied volatility versus strike price
* Validates recovery against the true volatility used in generation

### 4. Scenario Analysis

Simulates how option prices respond to:

* Changes in volatility (sigma)
* Changes in time to maturity (T)
* Changes in interest rate (r)

Each scenario isolates one variable while keeping others constant.

---

## Example Output

### Implied Volatility Validation

```
strike   market_price   true_vol   implied_vol
70.0     30.28          0.227      0.227
...
```

This confirms that the implied volatility solver accurately recovers the true volatility used to generate prices.

---

### Scenario Analysis

```
type            shock   sigma   T       r       price
volatility      +0.10   0.30    0.08    0.05    ...
time            +0.02   0.20    0.10    0.05    ...
interest_rate   +0.02   0.20    0.08    0.07    ...
```

This shows how option prices change in response to key risk factors.

---

## Configuration

All parameters are defined in `config.json`.

Example:

```
{
  "S": 100,
  "T": 0.082,
  "r": 0.05,
  "option_type": "call",

  "strike_range": { "min": 0.7, "max": 1.3 },
  "num_strikes": 25,

  "volatility_smile": {
    "base_vol": 0.2,
    "curvature": 0.3
  },

  "implied_vol_solver": {
    "tolerance": 1e-6,
    "max_iterations": 100,
    "vega_tolerance": 1e-8,
    "sigma_bounds": { "min": 1e-6, "max": 5.0 }
  },

  "scenario": {
    "K": 100,
    "sigma": 0.2,
    "time_min": 1e-6,
    "vol_shocks": [-0.1, -0.05, 0, 0.05, 0.1],
    "time_shocks": [-0.02, -0.01, 0, 0.01, 0.02],
    "rate_shocks": [-0.02, -0.01, 0, 0.01, 0.02]
  },

  "output": {
    "smile_plot": "volatility_smile.png"
  }
}
```

---

## Running the Project

```
python main.py
```

Outputs:

* Option chain with implied volatility
* Volatility smile plot saved to file
* Scenario analysis table

---

## What This Demonstrates

* Numerical methods for solving non-linear equations
* Application of financial models to derive market-implied quantities
* Sensitivity analysis of model outputs to input parameters
* Clean, modular, config-driven system design

---

## Limitations

* Assumes Black–Scholes (constant volatility, log-normal returns)
* Uses synthetic data instead of real market data
* Scenario analysis uses finite differences, not exact Greeks

---

## Possible Extensions

* Integration with real market data sources
* Volatility surface modeling
* Portfolio-level risk aggregation
* Analytical Greeks computation and visualization

---