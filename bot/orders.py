from bot.client import BinanceClient
from bot.config import ORDER_ENDPOINT


client = BinanceClient()


def place_market_order(symbol, side, quantity):

    params = {
        "symbol": symbol,
        "side": side,
        "type": "MARKET",
        "quantity": str(quantity)
    }

    return client.send_signed_request(
        "POST",
        ORDER_ENDPOINT,
        params
    )



def place_limit_order(symbol, side, quantity, price):

    params = {
        "symbol": symbol,
        "side": side,
        "type": "LIMIT",
        "timeInForce": "GTC",
        "quantity": str(quantity),
        "price": str(price)
    }

    return client.send_signed_request(
        "POST",
        ORDER_ENDPOINT,
        params
    )