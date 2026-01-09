from binance.client import Client
from config import API_KEY, API_SECRET, TESTNET_URL
from logger import logger

class BasicBot:
    def __init__(self):
        self.client = Client(API_KEY, API_SECRET)
        self.client.FUTURES_URL = TESTNET_URL + "/fapi"

    def market_order(self, symbol, side, quantity):
        try:
            order = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type="MARKET",
                quantity=quantity
            )
            logger.info(f"Market Order: {order}")
            print("Market Order Placed")
        except Exception as e:
            logger.error(f"Market Order Error: {e}")
            print("Error:", e)

    def limit_order(self, symbol, side, quantity, price):
        try:
            order = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type="LIMIT",
                quantity=quantity,
                price=price,
                timeInForce="GTC"
            )
            logger.info(f"Limit Order: {order}")
            print("Limit Order Placed")
        except Exception as e:
            logger.error(f"Limit Order Error: {e}")
            print("Error:", e)


def main():
    bot = BasicBot()
    print("=== Binance Futures Testnet Bot ===")

    symbol = input("Symbol (BTCUSDT): ").upper()
    side = input("Side (BUY/SELL): ").upper()
    order_type = input("Order Type (MARKET/LIMIT): ").upper()
    quantity = float(input("Quantity: "))

    if order_type == "MARKET":
        bot.market_order(symbol, side, quantity)
    elif order_type == "LIMIT":
        price = float(input("Price: "))
        bot.limit_order(symbol, side, quantity, price)
    else:
        print("Invalid order type")

if __name__ == "__main__":
    main()
