

from bot.client import BinanceClient
from pprint import pprint

client = BinanceClient()

account = client.account()

print("Available Balance:", account["availableBalance"])
print("Total Wallet Balance:", account["totalWalletBalance"])
print("Can Trade:", account["canTrade"])