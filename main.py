from src.download import download_stock_data, save_raw_data
ticker = 'AAPL'
data = download_stock_data(ticker)

print(data.head())
print(data.shape)
print(data.columns)
print(data.index)

save_raw_data(data, ticker)