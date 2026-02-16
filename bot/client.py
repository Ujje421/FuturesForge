import os
import logging
from binance.client import Client
from dotenv import load_dotenv
from tenacity import retry, wait_exponential, stop_after_attempt

load_dotenv()
logger = logging.getLogger(__name__)

class BinanceFuturesClient:
    def __init__(self):
        api_key = os.getenv("BINANCE_API_KEY")
        api_secret = os.getenv("BINANCE_API_SECRET")

        if not api_key or not api_secret:
            raise ValueError("API credentials missing")

        self.client = Client(api_key, api_secret)
        self.client.FUTURES_URL = "https://testnet.binancefuture.com/fapi"

    @retry(wait=wait_exponential(multiplier=1, min=2, max=10), stop=stop_after_attempt(5))
    def place_order(self, **kwargs):
        logger.info(f"Placing order: {kwargs}")
        response = self.client.futures_create_order(**kwargs)
        logger.info(f"Response: {response}")
        return response
