import time
import hmac
import hashlib
import requests
from urllib.parse import urlencode

from bot.config import API_KEY, API_SECRET, BASE_URL
from bot.logging_config import logger


class BinanceClient:

    def __init__(self):
        self.api_key = API_KEY
        self.secret_key = API_SECRET

    def _generate_signature(self, params):

        query_string = urlencode(params)

        signature = hmac.new(
            self.secret_key.encode(),
            query_string.encode(),
            hashlib.sha256
        ).hexdigest()

        return signature


    def send_signed_request(self, method, endpoint, params):

        params["timestamp"] = int(time.time() * 1000)

        signature = self._generate_signature(params)

        params["signature"] = signature

        url = BASE_URL + endpoint

        headers = {
            "X-MBX-APIKEY": self.api_key
        }

        logger.info(f"REQUEST: {method} {url}")
        logger.info(f"PARAMS: {params}")


        if method == "POST":
            response = requests.post(
                url,
                headers=headers,
                params=params
            )

        elif method == "GET":
            response = requests.get(
                url,
                headers=headers,
                params=params
            )

        else:
            raise Exception("Unsupported HTTP method")


        logger.info(f"RESPONSE: {response.text}")


        if response.status_code != 200:
            logger.error(response.text)
            raise Exception(response.text)


        return response.json()


    def server_time(self):

        url = BASE_URL + "/fapi/v1/time"

        response = requests.get(url)

        return response.json()