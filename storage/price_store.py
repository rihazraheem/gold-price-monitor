import json
import os

PRICE_FILE = "gold_history.json"

def get_last_price(default_price=None):
    if not os.path.exists(PRICE_FILE):
        return default_price
    try:
        with open(PRICE_FILE, "r") as f:
            stored_data = json.load(f)
            return stored_data.get("last_price", default_price)
    except (json.JSONDecodeError, KeyError):
        return default_price

def save_price(price):
    with open(PRICE_FILE, "w") as f:
        json.dump({"last_price": price}, f)
