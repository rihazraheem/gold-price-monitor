
#
#def fetch_current_price():
#    try:
#        response=requests.get(INDIAN_GOLD_API_URL, timeout=10)
#        response.raise_for_status()
#        data = response.json()
#        current_price = data.get("gold", {}).get(PURITY)
#        if current_price is None:
#            print(f"Price for {PURITY} not found in API response")
#        return float(current_price)
#    except requests.RequestException as e:
#        print("Failed to fetch price:", e)
#        return None
#    except ValueError:
#        print("Invalid price format from API")
#        return None
#
#import requests
#from config import GOLD_API_URL, GOLD_API_KEY, PURITY
#
#TROY_OUNCE_TO_GRAM = 31.1035
#
#def fetch_current_price():
#    try:
#        headers = {
#            "x-access-token": GOLD_API_KEY,
#            "Content-Type": "application/json"
#        }
#
#        response = requests.get(
#            GOLD_API_URL,
#            headers=headers,
#            timeout=10
#        )
#        response.raise_for_status()
#        data = response.json()
#
#        price_per_ounce = data.get("price")
#        if price_per_ounce is None:
#            return None
#
#        price_per_gram_24k = price_per_ounce / TROY_OUNCE_TO_GRAM
#
#        if PURITY == "22K":
#            price_per_gram_22k = price_per_gram_24k * (22 / 24)
#            return round(price_per_gram_22k, 2)
#
#        return round(price_per_gram_24k, 2)
#
#    except requests.RequestException as e:
#        print("Failed to fetch price:", e)
#        return None


import requests
from config import GOLD_API_URL

def fetch_current_price():
    try:
        response = requests.get(GOLD_API_URL, timeout=10)
        response.raise_for_status()

        data = response.json()
        price = data.get("price")

        if price is None:
            raise ValueError("Price not found in response")

        return float(price)

    except Exception as e:
        print(f"Failed to fetch price: {e}")
        return None

