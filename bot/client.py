import os
import time
import hmac
import hashlib
from urllib import response
import requests

from urllib.parse import urlencode
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("BINANCE_API_KEY")
SECRET_KEY = os.getenv("BINANCE_SECRET_KEY")

# This is the endpoint that worked for you
BASE_URL = "https://demo-fapi.binance.com"

session = requests.Session()

session.headers.update({
    "X-MBX-APIKEY": API_KEY
})


class BinanceClient:

    def __init__(self):
        self.base_url = BASE_URL

    def send_signed_request(
        self,
        method,
        endpoint,
        payload=None
    ):

        if payload is None:
            payload = {}

        payload["timestamp"] = self.get_server_time()
        payload["recvWindow"] = 10000

        query = urlencode(payload)

        signature = hmac.new(
            SECRET_KEY.encode(),
            query.encode(),
            hashlib.sha256
        ).hexdigest()

        url = (
            f"{self.base_url}"
            f"{endpoint}"
            f"?{query}"
            f"&signature={signature}"
        )

        if method == "GET":

            response = session.get(url)

        elif method == "POST":

            response = session.post(url)

        else:

            raise ValueError(
                "Unsupported HTTP method."
            )

        try:
            response.raise_for_status()
        except requests.exceptions.HTTPError:
            try:
                error = response.json()
                raise Exception(
                    f"Binance Error {error.get('code')}: {error.get('msg')}"
                )
            except Exception:
                raise Exception(
                    f"HTTP {response.status_code}\n{response.text}"
                )

        return response.json()

    def account(self):

        return self.send_signed_request(
            "GET",
            "/fapi/v2/account"
        )
    
    def get_server_time(self):
        response = requests.get(f"{BASE_URL}/fapi/v1/time")
        response.raise_for_status()
        return response.json()["serverTime"]