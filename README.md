# Stock Analyzer

A Python-based stock market analysis tool that retrieves financial data, analyzes historical stock prices, calculates technical indicators, and visualizes market trends.

## Features

- Retrieve stock information using Yahoo Finance.
- Display company name, currency, exchange, market capitalization, P/E ratio and EPS.
- Retrieve historical stock price data.
- Calculate historical price statistics:
  - Highest price
  - Lowest price
  - Average price
  - Percentage price change
- Calculate Simple Moving Averages:
  - SMA 50
  - SMA 200
- Visualize stock prices and moving averages using Matplotlib.

## Technologies

- Python
- yfinance
- pandas
- NumPy
- Matplotlib
- Git and GitHub

## Project Structure

```text
Stock-Analyzer/
│
├── main.py
├── stock_data.py
├── stock_analysis.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation

1. Clone the repository:

```bash
git clone https://github.com/reliczoran82-star/stock-analyzer.git
```

2. Navigate to the project directory:

```bash
cd stock-analyzer
```

3. Create a virtual environment:

```bash
python -m venv .venv
```

4. Activate the virtual environment on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

5. Install dependencies:

```bash
pip install -r requirements.txt
```

## Usage

Run the application:

```bash
python main.py
```

Enter a stock ticker symbol when prompted.

Example:

```text
Enter stock ticker: AAPL
```

The application retrieves available stock information, performs historical price analysis and displays a chart with SMA 50 and SMA 200.

## Data Source

Financial market data is retrieved through the Yahoo Finance service using the `yfinance` Python library.

Data availability, accuracy and update frequency depend on the data provider.

## Disclaimer

This project is intended for educational and informational purposes only. It does not provide investment advice or recommendations.

## Project Status

Version 1.0 – Initial development.

Future improvements:
- Fundamental financial analysis (ROE, ROA, profit margins).
- Financial statement analysis.
- Revenue and earnings growth analysis.
- Free Cash Flow analysis.
- Excel report generation.
- AI-powered financial summaries.

## Author

Zoran Relic

GitHub: https://github.com/reliczoran82-star