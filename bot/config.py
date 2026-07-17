from dotenv import load_dotenv
import os

load_dotenv()

API_KEY = os.getenv("API_KEY")
API_SECRET = os.getenv("API_SECRET")

BASE_URL = "https://testnet.binancefuture.com"

ORDER_ENDPOINT = "/fapi/v1/order"
TIME_ENDPOINT = "/fapi/v1/time"