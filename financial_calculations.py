
import pandas as pd


def get_statement_value(report, item, period_index=0):
    """
    Retrieve a financial value from a pandas financial statement.
    Returns None if the item or value is unavailable.
    """

    if item not in report.index:
        return None

    if period_index >= len(report.columns):
        return None

    value = report.loc[item].iloc[period_index]

    if pd.isna(value):
        return None

    return float(value)


def calculate_growth(current, previous):

    if current is None or previous is None:
        return None

    if previous == 0:
        return None

    return (current / previous - 1) * 100


def calculate_annual_metrics(statements):

    income = statements["annual"]["income"]
    balance = statements["annual"]["balance"]
    cashflow = statements["annual"]["cashflow"]

    # INCOME STATEMENT

    revenue = get_statement_value(income, "Total Revenue", 0)
    previous_revenue = get_statement_value(income, "Total Revenue", 1)

    net_income = get_statement_value(income, "Net Income", 0)
    operating_income = get_statement_value(income, "Operating Income", 0)

    ebit = get_statement_value(income, "EBIT", 0)

    tax_rate = get_statement_value(
        income, "Tax Rate For Calcs", 0
    )

    invested_capital = get_statement_value(
        balance, "Invested Capital", 0
    )

    previous_invested_capital = get_statement_value(
        balance, "Invested Capital", 1
    )

    # BALANCE SHEET

    total_assets = get_statement_value(balance, "Total Assets", 0)
    previous_assets = get_statement_value(balance, "Total Assets", 1)

    equity = get_statement_value(balance, "Stockholders Equity", 0)
    previous_equity = get_statement_value(balance, "Stockholders Equity", 1)

    current_assets = get_statement_value(balance, "Current Assets", 0)
    current_liabilities = get_statement_value(
        balance, "Current Liabilities", 0
    )

    # CASH FLOW

    operating_cash_flow = get_statement_value(
        cashflow, "Operating Cash Flow", 0
    )

    capital_expenditure = get_statement_value(
        cashflow, "Capital Expenditure", 0
    )

    reported_fcf = get_statement_value(cashflow, "Free Cash Flow", 0)

    previous_fcf = get_statement_value(
        cashflow, "Free Cash Flow", 1
    )

    # CALCULATIONS

    revenue_growth = calculate_growth(
        revenue, previous_revenue
    )

    net_profit_margin = None

    if net_income is not None and revenue not in (None, 0):
        net_profit_margin = net_income / revenue * 100

    operating_margin = None

    if operating_income is not None and revenue not in (None, 0):
        operating_margin = operating_income / revenue * 100

    roe = None

    if equity is not None and previous_equity is not None:
        average_equity = (equity + previous_equity) / 2

        if average_equity > 0 and net_income is not None:
            roe = net_income / average_equity * 100

    roa = None

    roic = calculate_roic(
    ebit,
    tax_rate,
    invested_capital,
    previous_invested_capital
    )

    if total_assets is not None and previous_assets is not None:
        average_assets = (total_assets + previous_assets) / 2

        if average_assets > 0 and net_income is not None:
            roa = net_income / average_assets * 100

    current_ratio = None

    if current_assets is not None and current_liabilities not in (None, 0):
        current_ratio = current_assets / current_liabilities

    # CapEx is normally reported as a negative cash flow.
    calculated_fcf = None

    if operating_cash_flow is not None and capital_expenditure is not None:
        calculated_fcf = operating_cash_flow + capital_expenditure

    fcf_growth = calculate_growth(
        reported_fcf, previous_fcf
    )

    return {
        "revenue": revenue,
        "revenue_growth": revenue_growth,
        "net_income": net_income,
        "net_profit_margin": net_profit_margin,
        "operating_margin": operating_margin,
        "roe": roe,
        "roa": roa,
        "roic": roic,
        "current_ratio": current_ratio,
        "operating_cash_flow": operating_cash_flow,
        "capital_expenditure": capital_expenditure,
        "reported_fcf": reported_fcf,
        "calculated_fcf": calculated_fcf,
        "fcf_growth": fcf_growth
    }


def display_annual_metrics(metrics):

    print("\n" + "=" * 55)
    print("       INDEPENDENT FINANCIAL CALCULATIONS")
    print("=" * 55)

    print("\n[PROFITABILITY]")

    print(f"Revenue: {metrics['revenue']:,.0f}" if metrics['revenue'] is not None else "Revenue: N/A")

    print(f"Revenue Growth: {metrics['revenue_growth']:.2f}%" if metrics['revenue_growth'] is not None else "Revenue Growth: N/A")

    print(f"Net Profit Margin: {metrics['net_profit_margin']:.2f}%" if metrics['net_profit_margin'] is not None else "Net Profit Margin: N/A")

    print(f"Operating Margin: {metrics['operating_margin']:.2f}%" if metrics['operating_margin'] is not None else "Operating Margin: N/A")

    print(f"ROE: {metrics['roe']:.2f}%" if metrics['roe'] is not None else "ROE: N/A")

    print(f"ROA: {metrics['roa']:.2f}%" if metrics['roa'] is not None else "ROA: N/A")

    print(
        f"ROIC: {metrics['roic']:.2f}%"
        if metrics['roic'] is not None
        else "ROIC: N/A"
    )

    print("\n[LIQUIDITY]")

    print(f"Current Ratio: {metrics['current_ratio']:.2f}" if metrics['current_ratio'] is not None else "Current Ratio: N/A")

    print("\n[CASH FLOW]")

    print(f"Operating Cash Flow: {metrics['operating_cash_flow']:,.0f}" if metrics['operating_cash_flow'] is not None else "Operating Cash Flow: N/A")

    print(f"Capital Expenditure: {metrics['capital_expenditure']:,.0f}" if metrics['capital_expenditure'] is not None else "Capital Expenditure: N/A")

    print(f"Reported FCF: {metrics['reported_fcf']:,.0f}" if metrics['reported_fcf'] is not None else "Reported FCF: N/A")

    print(f"Calculated FCF: {metrics['calculated_fcf']:,.0f}" if metrics['calculated_fcf'] is not None else "Calculated FCF: N/A")

    print(f"FCF Growth: {metrics['fcf_growth']:.2f}%" if metrics['fcf_growth'] is not None else "FCF Growth: N/A")

    print("\n" + "=" * 55)


def calculate_historical_metrics(statements):

    income = statements["annual"]["income"]
    balance = statements["annual"]["balance"]
    cashflow = statements["annual"]["cashflow"]

    historical_data = []

    for i in range(len(income.columns)):

        year = income.columns[i].year

        revenue = get_statement_value(
            income, "Total Revenue", i
        )

        net_income = get_statement_value(
            income, "Net Income", i
        )

        operating_income = get_statement_value(
            income, "Operating Income", i
        )

        total_assets = get_statement_value(
            balance, "Total Assets", i
        )

        equity = get_statement_value(
            balance, "Stockholders Equity", i
        )

        operating_cash_flow = get_statement_value(
            cashflow, "Operating Cash Flow", i
        )

        capex = get_statement_value(
            cashflow, "Capital Expenditure", i
        )

        reported_fcf = get_statement_value(
            cashflow, "Free Cash Flow", i
        )

        previous_revenue = get_statement_value(
            income, "Total Revenue", i + 1
        )

        previous_equity = get_statement_value(
            balance, "Stockholders Equity", i + 1
        )

        previous_assets = get_statement_value(
            balance, "Total Assets", i + 1
        )

        previous_fcf = get_statement_value(
            cashflow, "Free Cash Flow", i + 1
        )

        revenue_growth = calculate_growth(
            revenue, previous_revenue
        )
        ebit = get_statement_value(income, "EBIT", i)

        tax_rate = get_statement_value(
            income, "Tax Rate For Calcs", i
        )

        invested_capital = get_statement_value(
            balance, "Invested Capital", i
        )

        previous_invested_capital = get_statement_value(
            balance, "Invested Capital", i + 1
        )
        net_margin = None

        if net_income is not None and revenue not in (None, 0):
            net_margin = net_income / revenue * 100

        operating_margin = None

        if operating_income is not None and revenue not in (None, 0):
            operating_margin = operating_income / revenue * 100

        roe = None

        if equity is not None and previous_equity is not None:
            average_equity = (equity + previous_equity) / 2

            if average_equity > 0 and net_income is not None:
                roe = net_income / average_equity * 100

        roa = None

        roic = calculate_roic(
            ebit,
            tax_rate,
            invested_capital,
            previous_invested_capital
        )

        if total_assets is not None and previous_assets is not None:
            average_assets = (total_assets + previous_assets) / 2

            if average_assets > 0 and net_income is not None:
                roa = net_income / average_assets * 100

        current_fcf = None

        if operating_cash_flow is not None and capex is not None:
            current_fcf = operating_cash_flow + capex

        fcf_growth = calculate_growth(
            reported_fcf, previous_fcf
        )

        historical_data.append({

            "Year": year,
            "Revenue": revenue,
            "Revenue Growth (%)": revenue_growth,
            "Net Margin (%)": net_margin,
            "Operating Margin (%)": operating_margin,
            "ROE (%)": roe,
            "ROA (%)": roa,
            "ROIC (%)": roic,
            "FCF": current_fcf,
            "FCF Growth (%)": fcf_growth

        })

    return historical_data


def display_historical_metrics(historical_data):

    print("\n" + "=" * 110)
    print("                 FIVE-YEAR FINANCIAL PERFORMANCE")
    print("=" * 110)

    headers = [
        "Year",
        "Revenue Growth",
        "Net Margin",
        "Operating Margin",
        "ROE",
        "ROA",
        "ROIC",
        "FCF Growth"
    ]

    print(
        f"{headers[0]:<8}"
        f"{headers[1]:<18}"
        f"{headers[2]:<15}"
        f"{headers[3]:<20}"
        f"{headers[4]:<12}"
        f"{headers[5]:<12}"
        f"{headers[6]:<12}"
        f"{headers[7]:<15}"
    )

    print("-" * 110)

    for row in historical_data:

        def fmt(value):
            return "N/A" if value is None else f"{value:.2f}%"

        print(
            f"{row['Year']:<8}"
            f"{fmt(row['Revenue Growth (%)']):<18}"
            f"{fmt(row['Net Margin (%)']):<15}"
            f"{fmt(row['Operating Margin (%)']):<20}"
            f"{fmt(row['ROE (%)']):<12}"
            f"{fmt(row['ROA (%)']):<12}"
            f"{fmt(row['ROIC (%)']):<12}"
            f"{fmt(row['FCF Growth (%)']):<15}"
        )

    print("=" * 110)


def calculate_roic(ebit, tax_rate, invested_capital,
                   previous_invested_capital):

    if any(value is None for value in [
        ebit,
        tax_rate,
        invested_capital,
        previous_invested_capital
    ]):
        return None

    average_invested_capital = (
        invested_capital + previous_invested_capital
    ) / 2

    if average_invested_capital <= 0:
        return None

    nopat = ebit * (1 - tax_rate)

    roic = nopat / average_invested_capital * 100

    return roic
