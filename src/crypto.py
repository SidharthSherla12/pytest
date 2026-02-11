import requests

def get_bitcoin_price():
    # This calls a real external API
    response = requests.get("https://api.coinbase.com/v2/prices/spot?currency=USD")
    data = response.json()
    return float(data["data"]["amount"])

