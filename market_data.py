import yfinance as yf
import pandas as pd
import numpy as np

ticker = input("Enter Stock Ticker: ").upper()
stock = yf.Ticker(ticker)
data = stock.history(period="5y")

prices = data["Close"]
log_returns = np.log(prices/prices.shift(1))
log_returns = log_returns.dropna()
print(log_returns.head())




# Estimate annualized drift and volatility
trading_days = 252

daily_mean = log_returns.mean()
daily_std = log_returns.std()

sigma = daily_std * np.sqrt(trading_days)
mu = daily_mean * trading_days + 0.5 * sigma**2

print(f"Annualized Drift: {mu:.2%}")
print(f"Annualized Volatility: {sigma:.2%}")




# Simulate one trading day using GBM
S0 = prices.iloc[-1]
dt = 1 / trading_days

Z = np.random.normal(0, 1)

S1 = S0 * np.exp(
    (mu - 0.5 * sigma**2) * dt
    + sigma * np.sqrt(dt) * Z
)

print(f"Starting Price: ${S0:.2f}")
print(f"Simulated Next-Day Price: ${S1:.2f}")