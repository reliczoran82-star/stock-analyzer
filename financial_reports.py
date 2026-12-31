
def display_report_overview(statements):

    print("\n" + "=" * 60)
    print("             FINANCIAL REPORT OVERVIEW")
    print("=" * 60)

    for period, reports in statements.items():

        print(f"\n[{period.upper()} REPORTS]")

        for report_name, report_data in reports.items():

            print(f"\n{report_name.upper()}")

            if report_data is None or report_data.empty:
                print("No data available.")
                continue

            print(f"Available periods: {len(report_data.columns)}")

            print("Dates:")

            for date in report_data.columns:
                print(f"  - {date}")

            print(f"Number of financial items: {len(report_data.index)}")

    print("\n" + "=" * 60)

def inspect_financial_items(statements):

    income = statements["annual"]["income"]
    balance = statements["annual"]["balance"]
    cashflow = statements["annual"]["cashflow"]

    print("\n========== INCOME STATEMENT ITEMS ==========")

    for item in income.index:
        print(item)

    print("\n========== BALANCE SHEET ITEMS ==========")

    for item in balance.index:
        print(item)

    print("\n========== CASH FLOW ITEMS ==========")

    for item in cashflow.index:
        print(item)


def display_selected_financial_data(statements):

    selected_items = {

        "INCOME STATEMENT": [
            "Total Revenue",
            "Operating Income",
            "EBIT",
            "Net Income",
            "Normalized EBITDA",
            "Gross Profit"
        ],

        "BALANCE SHEET": [
            "Total Assets",
            "Stockholders Equity",
            "Total Debt",
            "Net Debt",
            "Current Assets",
            "Current Liabilities",
            "Invested Capital",
            "Working Capital"
        ],

        "CASH FLOW": [
            "Operating Cash Flow",
            "Capital Expenditure",
            "Free Cash Flow",
            "Depreciation And Amortization",
            "Stock Based Compensation",
            "Cash Dividends Paid"
        ]
    }

    report_mapping = {
        "INCOME STATEMENT": statements["annual"]["income"],
        "BALANCE SHEET": statements["annual"]["balance"],
        "CASH FLOW": statements["annual"]["cashflow"]
    }

    for report_name, items in selected_items.items():

        report = report_mapping[report_name]

        print("\n" + "=" * 70)
        print(report_name)
        print("=" * 70)

        for item in items:

            print(f"\n{item}:")

            if item not in report.index:
                print("Data not available")
                continue

            values = report.loc[item]

            for date, value in values.items():

                if value is not None:
                    print(f"  {date.date()}: {value:,.2f}")
