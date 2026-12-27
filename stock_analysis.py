import yfinance as yf
import pandas as pd
import matplotlib.pyplot as plt

def get_historical_data(ticker):

    stock = yf.Ticker(ticker)

    history = stock.history(period="2y")

    return history


def calculate_statistics(history):

    highest_price = history["Close"].max()
    lowest_price = history["Close"].min()
    average_price = history["Close"].mean()

    first_price = history["Close"].iloc[0]
    last_price = history["Close"].iloc[-1]

    percentage_change = ((last_price - first_price) / first_price) * 100

    return highest_price, lowest_price, average_price, percentage_change


def display_statistics(statistics):

    highest, lowest, average, change = statistics

    print("\n========== PRICE ANALYSIS ==========")

    print(f"Highest price: {highest:.2f}")
    print(f"Lowest price: {lowest:.2f}")
    print(f"Average price: {average:.2f}")
    print(f"Price change: {change:.2f}%")

    print("====================================")

def calculate_moving_averages(history):

    history["SMA_50"] = history["Close"].rolling(window=50).mean()

    history["SMA_200"] = history["Close"].rolling(window=200).mean()

    return history

def plot_stock_chart(history, ticker):

    plt.figure(figsize=(14, 7))

    plt.plot(history.index, history["Close"], label="Closing Price")

    plt.plot(history.index, history["SMA_50"], label="SMA 50")

    plt.plot(history.index, history["SMA_200"], label="SMA 200")

    plt.title(f"{ticker} - Stock Price Analysis")

    plt.xlabel("Date")
    plt.ylabel("Price (USD)")

    plt.legend()
    plt.grid(True)

    plt.tight_layout()

    plt.show()

    