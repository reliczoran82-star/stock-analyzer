from stock_data import get_stock_info, display_stock_info
from stock_analysis import get_historical_data, calculate_statistics, display_statistics
from stock_analysis import (
    get_historical_data,
    calculate_statistics,
    display_statistics,
    calculate_moving_averages,
    plot_stock_chart
)

def main():
    print("==========================")
    print("       STOCK ANALYZER")
    print("==========================")

currencies = ["USD", "EUR", "GBP"]

def get_stock_data():
    stock = input("Enter stock ticker: ").strip().upper()
    currency = input("Enter currency: ").strip().upper()
    exchange = input("Enter exchange: ").strip().upper()
    company = input("Enter company name: ").strip()

    return stock, currency, company, exchange

def display_stock_data(stock, currency, company, exchange):

    print("\n--------------------------")
    print(f"Stock ticker: {stock}")
    print(f"Company name: {company}")
    print(f"Currency: {currency}")
    print(f"Exchange: {exchange}")
    print("Stock Analyzer is running!")
    print("--------------------------")

def main():
    print("==========================")
    print("       STOCK ANALYZER")
    print("==========================")

    stock, currency, company, exchange = get_stock_data()

    if not stock:
        print("Error: Stock ticker cannot be empty!")
        return

    if not company:
        company = "Unknown company"

    if currency not in currencies:
        print("Invalid currency!")
        return

    display_stock_data(stock, currency, company, exchange)

    info = get_stock_info(stock)

    display_stock_info(info)

    history = get_historical_data(stock)

    if history.empty:
        print("No historical data available!")
        return

    statistics = calculate_statistics(history)

    display_statistics(statistics)

    history = calculate_moving_averages(history)

    plot_stock_chart(history, stock)

   


if __name__ == "__main__":
    main()