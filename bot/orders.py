from bot.client import BinanceClient
from bot.logging_config import logger
import time

client = BinanceClient()


class OrderManager:

    @staticmethod
    def market_order(symbol, side, quantity):

        payload = {
            "symbol": symbol,
            "side": side,
            "type": "MARKET",
            "quantity": quantity
        }

        logger.info(f"Market Order Request: {payload}")

        response = client.send_signed_request(
            "POST",
            "/fapi/v1/order",
            payload
        )

        time.sleep(1)

        order = client.send_signed_request(
            "GET",
            "/fapi/v1/order",
            {
                "symbol": symbol,
                "orderId": response["orderId"]
            }
        )

        logger.info(f"Market Order Response: {order}")

        return order

    @staticmethod
    def limit_order(symbol, side, quantity, price):

        payload = {
            "symbol": symbol,
            "side": side,
            "type": "LIMIT",
            "quantity": quantity,
            "price": price,
            "timeInForce": "GTC"
        }

        logger.info(f"Limit Order Request: {payload}")

        response = client.send_signed_request(
            "POST",
            "/fapi/v1/order",
            payload
        )

        time.sleep(1)

        order = client.send_signed_request(
            "GET",
            "/fapi/v1/order",
            {
                "symbol": symbol,
                "orderId": response["orderId"]
            }
        )

        logger.info(f"Limit Order Response: {order}")

        return order