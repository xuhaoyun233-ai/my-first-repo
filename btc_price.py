import ccxt

exchange = ccxt.binance()
ticker = exchange.fetch_ticker('BTC/USDT')
print(f"比特币当前价格: ${ticker['last']:,.2f}")
print(f"24h最高: ${ticker['high']:,.2f}")
print(f"24h最低: ${ticker['low']:,.2f}")
