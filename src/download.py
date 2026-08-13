import yfinance as yf

def download_stock_data(ticker):
    data = yf.download(ticker,period = "1y")
    return data

def save_raw_data(data, ticker):
    file_path = f"data/raw/{ticker}_raw_data.csv"
    data.to_csv(file_path)
    print(f"Raw data for {ticker} saved to {file_path}")
