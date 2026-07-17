import argparse
from colorama import Fore, init

from bot.orders import OrderManager
from bot.validators import *

init(autoreset=True)

parser = argparse.ArgumentParser(
    description="Binance Futures Trading Bot"
)

parser.add_argument("--symbol", required=True)
parser.add_argument("--side", required=True)
parser.add_argument("--type", required=True)
parser.add_argument("--quantity", required=True)
parser.add_argument("--price")

args = parser.parse_args()

try:

    symbol = validate_symbol(args.symbol)

    side = validate_side(args.side)

    order_type = validate_order_type(args.type)

    quantity = validate_quantity(args.quantity)

    print("=" * 45)
    print("ORDER REQUEST")
    print("=" * 45)

    print(f"Symbol   : {symbol}")
    print(f"Side     : {side}")
    print(f"Type     : {order_type}")
    print(f"Quantity : {quantity}")

    if order_type == "MARKET":

        response = OrderManager.market_order(
            symbol,
            side,
            quantity
        )

    else:

        price = validate_price(args.price)

        print(f"Price    : {price}")

        response = OrderManager.limit_order(
            symbol,
            side,
            quantity,
            price
        )

    print()

    print(Fore.GREEN + "ORDER SUCCESSFUL")

    print("-" * 45)

    print("Order ID      :", response.get("orderId"))
    print("Status        :", response.get("status"))
    print("Executed Qty  :", response.get("executedQty"))
    print("Average Price :", response.get("avgPrice"))

except Exception as e:

    print(Fore.RED + "ORDER FAILED")
    print(e)