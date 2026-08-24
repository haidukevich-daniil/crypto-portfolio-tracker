import requests

def get_current_price(coin_name):
    symbol = coin_name.upper() + "USDT"

    url = "https://api.binance.com/api/v3/ticker/price"

    try:
        response = requests.get(url, params={"symbol": symbol}, timeout=5)
        data = response.json()
        return float(data["price"])
    except (requests.RequestException, KeyError):
        print(f"Could not fetch price for {coin_name}")
        return 