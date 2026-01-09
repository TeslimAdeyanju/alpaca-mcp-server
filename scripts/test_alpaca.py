from alpaca.trading.client import TradingClient

api_key = "PKNFMNK64Q4YTIGAHBGLBWRYDQ"
secret_key = "8R57TXPhN2FWd2efPkUVENiy1HTW73PEyHGp8o99ziVC"

try:
    client = TradingClient(api_key, secret_key, paper=True, url_override="https://paper-api.alpaca.markets")
    account = client.get_account()
    print(f"✓ API credentials are valid!")
    print(f"Account Status: {account.status}")
    print(f"Buying Power: ${account.buying_power}")
    print(f"Portfolio Value: ${account.portfolio_value}")
except Exception as e:
    print(f"✗ Error: {e}")
