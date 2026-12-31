
import math


def get_value(info, *keys):
    """Return the first available numeric value from Yahoo Finance."""

    for key in keys:
        value = info.get(key)

        if value is None:
            continue

        try:
            number = float(value)

            if math.isfinite(number):
                return number

        except (TypeError, ValueError):
            continue

    return None


def format_percentage(value):

    if value is None:
        return "N/A"

    return f"{value * 100:.2f}%"


def format_number(value, decimals=2):

    if value is None:
        return "N/A"

    return f"{value:,.{decimals}f}"


def format_money(value, currency):

    if value is None:
        return "N/A"

    return f"{value:,.0f} {currency}"


def calculate_net_debt_to_ebitda(info):

    total_debt = get_value(info, "totalDebt")
    total_cash = get_value(info, "totalCash")
    ebitda = get_value(info, "ebitda")

    if total_debt is None or total_cash is None:
        return None

    if ebitda is None or ebitda <= 0:
        return None

    net_debt = total_debt - total_cash

    return net_debt / ebitda


def calculate_fcf_yield(info):

    free_cash_flow = get_value(info, "freeCashflow")
    market_cap = get_value(info, "marketCap")

    if free_cash_flow is None:
        return None

    if market_cap is None or market_cap <= 0:
        return None

    return free_cash_flow / market_cap


def display_fundamental_analysis(info):

    currency = info.get("currency", "N/A")

    # VALUATION

    pe = get_value(info, "trailingPE")
    peg = get_value(info, "trailingPegRatio", "pegRatio")
    pb = get_value(info, "priceToBook")
    ev_ebitda = get_value(info, "enterpriseToEbitda")

    # PROFITABILITY

    roe = get_value(info, "returnOnEquity")
    roic = get_value(info, "returnOnCapital")
    net_margin = get_value(info, "profitMargins")
    operating_margin = get_value(info, "operatingMargins")

    # FINANCIAL HEALTH

    debt_to_equity = get_value(info, "debtToEquity")

    if debt_to_equity is not None:
        debt_to_equity = debt_to_equity / 100

    net_debt_ebitda = calculate_net_debt_to_ebitda(info)
    current_ratio = get_value(info, "currentRatio")

    # CASH FLOW

    free_cash_flow = get_value(info, "freeCashflow")
    fcf_yield = calculate_fcf_yield(info)

    # DIVIDENDS

    dividend_yield = get_value(
    info,
    "trailingAnnualDividendYield",
    "dividendYield"
    )
    payout_ratio = get_value(info, "payoutRatio")

    print("\n" + "=" * 55)
    print("              FUNDAMENTAL ANALYSIS")
    print("=" * 55)

    print("\n[1] VALUATION")

    print(f"P/E Ratio:          {format_number(pe)}")
    print(f"PEG Ratio:          {format_number(peg)}")
    print(f"P/B Ratio:          {format_number(pb)}")
    print(f"EV/EBITDA:          {format_number(ev_ebitda)}")

    print("\n[2] PROFITABILITY")

    print(f"ROE:                {format_percentage(roe)}")
    print(f"ROIC:               {format_percentage(roic)}")
    print(f"Net Profit Margin:  {format_percentage(net_margin)}")
    print(f"Operating Margin:   {format_percentage(operating_margin)}")

    print("\n[3] FINANCIAL HEALTH")

    print(f"Debt-to-Equity:     {format_number(debt_to_equity)}x")
    print(f"Net Debt/EBITDA:    {format_number(net_debt_ebitda)}x")
    print(f"Current Ratio:      {format_number(current_ratio)}")

    print("\n[4] CASH FLOW")

    print(f"Free Cash Flow:     {format_money(free_cash_flow, currency)}")
    print(f"FCF Yield:          {format_percentage(fcf_yield)}")

    print("\n[5] DIVIDENDS")

    print(f"Dividend Yield:     {format_percentage(dividend_yield)}")
    print(f"Payout Ratio:       {format_percentage(payout_ratio)}")

    print("\n" + "=" * 55)
