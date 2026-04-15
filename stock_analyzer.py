import yfinance as y
import pandas as pd

ticker = input("Enter a stock ticker to pull data for: ")

ticker = y.Ticker(ticker)
industryKey = ticker.info['industryKey']
tickerIndustry = y.Industry(industryKey)
top_companies = tickerIndustry.top_companies

industryTickers = tickerIndustry.top_companies['name'].index.array

tickerString = ""

industryTickers

for t in industryTickers:
    tickerString += (" " + t)

tickerString

industryTickers = y.Tickers(tickerString)

METRICS = [
    "trailingPE",
    "fiveYearAvgDividendYield",   
    "averageVolume",
    "fiftyTwoWeekLow",
    "fiftyTwoWeekHigh",
    "priceToSalesTrailing12Months",
    "shortRatio",
    "shortPercentOfFloat",
    "bookValue",
    "priceToBook",
    "trailingEps",
    "enterpriseToRevenue",
    "enterpriseToEbitda",
    "currentPrice",
    "totalCash",
    "totalCashPerShare",
    "ebitda",
    "totalDebt",
    "totalRevenue",
    "debtToEquity",
    "revenuePerShare",
    "freeCashflow",               
    "operatingCashflow",          
    "averageAnalystRating",
]

symbols = industryTickers.symbols

records = pd.DataFrame(columns=METRICS,index=symbols)

for symbol in symbols:
    try:
        info = industryTickers.tickers.get(symbol).info
    except Exception as e:
        print(f"[WARN] Could not fetch info for {symbol}: {e}")
        continue
    for metric in METRICS:
        records.loc[symbol,metric] = info.get(metric)

path = input("Enter a file path to store output in a CSV: ")

records.to_csv(f"{path}.csv")

    


