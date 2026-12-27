import yfinance as yf


def get_stock_info(ticker):

    stock = yf.Ticker(ticker)

    info = stock.info

    return info


def display_stock_info(info):

    print("\n========== STOCK INFORMATION ==========")

    print(f"Company: {info.get('longName', 'N/A')}")
    print(f"Currency: {info.get('currency', 'N/A')}")
    print(f"Exchange: {info.get('exchange', 'N/A')}")
    print(f"Current price: {info.get('currentPrice', 'N/A')}")
    print(f"Market cap: {info.get('marketCap', 'N/A')}")
    print(f"P/E ratio: {info.get('trailingPE', 'N/A')}")
    print(f"EPS: {info.get('trailingEps', 'N/A')}")

    print("=======================================")