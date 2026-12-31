import yfinance as yf
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

ticker = input("Enter Stock Ticker: ").upper()
stock = yf.Ticker(ticker)
data = stock.history(period="5y")
#print(data.head())

prices = data["Close"]
log_returns = np.log(prices/prices.shift(1))
log_returns = log_returns.dropna()
#print(log_returns.head())

#Estimate drift and volatility
trading_days = 252
daily_mean = log_returns.mean()
daily_std = log_returns.std()
sigma = daily_std * np.sqrt(trading_days)
mu = daily_mean * trading_days + 0.5 * sigma**2
print(f"Annualized Drift: {mu:.2%}")
print(f"Annualized Volatility: {sigma:.2%}")

#Simulate one trading day, Geomectric Brownian Motion
S0 = prices.iloc[-1]
dt = 1 / trading_days
Z = np.random.normal(0, 1)
S1 = S0 * np.exp((mu - 0.5 * sigma**2) * dt + sigma * np.sqrt(dt) * Z)
print(f"Starting Price: ${S0:.2f}")
print(f"Simulated Next-Day Price: ${S1:.2f}")

sim_days = 252
sim_prices = np.zeros(sim_days + 1)
sim_prices[0] = S0
for t in range(1, sim_days + 1):
    Z = np.random.normal(0, 1)
    sim_prices[t] = sim_prices[t-1] * np.exp((mu - 0.5 * sigma**2) * dt + sigma * np.sqrt(dt) * Z)
print(sim_prices)

plt.plot(sim_prices)
plt.title(f"{ticker} - Simulated Stock Price")
plt.xlabel("Trading Days")
plt.ylabel("Price of Stock")
plt.grid(True)
plt.show()