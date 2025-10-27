from pybit.unified_trading import HTTP
import requests
import time

# === Налаштування ===
BYBIT_API_KEY = "ТВІЙ_BYBIT_API_KEY"
BYBIT_API_SECRET = "ТВІЙ_BYBIT_API_SECRET"
TELEGRAM_TOKEN = "ТВІЙ_TELEGRAM_TOKEN"
CHAT_ID = "ТВІЙ_CHAT_ID"

SYMBOLS = ["BTCUSDT", "ETHUSDT", "SOLUSDT"]
THRESHOLD = 0.5  # % зміни для сповіщення

session = HTTP(testnet=False, api_key=BYBIT_API_KEY, api_secret=BYBIT_API_SECRET)
prev_prices = {}

def send_telegram(message):
    url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"
    data = {"chat_id": CHAT_ID, "text": message}
    requests.post(url, data=data)

while True:
    try:
        for symbol in SYMBOLS:
            ticker = session.get_tickers(category="linear", symbol=symbol)["result"]["list"][0]
            price = float(ticker["lastPrice"])
            if symbol in prev_prices:
                change = (price - prev_prices[symbol]) / prev_prices[symbol] * 100
                if abs(change) >= THRESHOLD:
                    msg = f"📊 {symbol}: {change:.2f}%\n{prev_prices[symbol]} → {price}"
                    send_telegram(msg)
            prev_prices[symbol] = price
        time.sleep(60)
    except Exception as e:
        print("❌ Помилка:", e)
        time.sleep(10)
