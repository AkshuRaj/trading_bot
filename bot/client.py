from binance.client import Client
from dotenv import load_dotenv
import os

load_dotenv()

API_KEY = os.getenv("BINANCE_API_KEY")
API_SECRET = os.getenv("BINANCE_SECRET_KEY")


def get_client():
    client = Client(API_KEY, API_SECRET)

    # IMPORTANT: Spot Testnet URL
    client.API_URL = "https://testnet.binance.vision/api"

    return client


if __name__ == "__main__":
    client = get_client()
    print(client.get_account())