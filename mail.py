import requests
import json

url = "https://api.binance.com/api/v3/ticker/price?symbol=BTCUSDT"
data = requests.get(url)
data = data.json()
print(f"Цена {data['symbol']} - {data['price']}")