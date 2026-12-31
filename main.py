from stock_data import get_stock_info, display_stock_info
from stock_analysis import get_historical_data, calculate_statistics, display_statistics
from stock_analysis import (
    get_historical_data,
    calculate_statistics,
    display_statistics,
    calculate_moving_averages,
    plot_stock_chart
)
from fundamental_analysis import display_fundamental_analysis
from stock_data import get_all_financial_statements
from financial_reports import display_report_overview
from financial_reports import inspect_financial_items
from financial_reports import display_selected_financial_data
from financial_calculations import (
    calculate_annual_metrics,
    display_annual_metrics
)
from financial_calculations import (
    calculate_annual_metrics,
    display_annual_metrics,
    calculate_historical_metrics,
    display_historical_metrics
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
    print("\n========== DATA DIAGNOSTICS ==========")

    keys = [
        "marketCap",
        "freeCashflow",
        "dividendYield",
        "trailingAnnualDividendYield",
        "payoutRatio",
        "trailingPE",
        "trailingPegRatio",
        "pegRatio",
        "returnOnEquity"
    ]

    for key in keys:
        print(f"{key}: {info.get(key)}")

    print("======================================")

    display_stock_info(info)

    display_fundamental_analysis(info)

    history = get_historical_data(stock)

    if history.empty:
        print("No historical data available!")
        return

    statistics = calculate_statistics(history)

    display_statistics(statistics)

    history = calculate_moving_averages(history)

    plot_stock_chart(history, stock)

    statements = get_all_financial_statements(stock)
    income = statements["annual"]["income"]
    balance = statements["annual"]["balance"]

    print("\n========== ROIC DATA CHECK ==========")

    for item in ["EBIT", "Tax Rate For Calcs"]:
        print(f"\n{item}:")
        print(income.loc[item] if item in income.index else "N/A")

    item = "Invested Capital"

    print(f"\n{item}:")
    print(balance.loc[item] if item in balance.index else "N/A")

    print("=====================================")
    
    metrics = calculate_annual_metrics(statements)

    display_annual_metrics(metrics)

    display_report_overview(statements)
    display_selected_financial_data(statements)
    inspect_financial_items(statements)

    historical_data = calculate_historical_metrics(statements)

    display_historical_metrics(historical_data)


   


if __name__ == "__main__":
    main()