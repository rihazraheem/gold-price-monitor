from services.price_fetcher import fetch_current_price
from storage.price_store import get_last_price, save_price
from services.price_checker import is_price_dropped
from services.notifier import send_telegram_notification
from config import DROP_THRESHOLD, PURITY

def run():
    print("Running gold price monitor...")

    current_price = fetch_current_price()
    print("Current price:", current_price)

    if current_price is None:
        print("Fetch failed, exiting")
        return

    last_price = get_last_price()
    print("Last price:", last_price)

    if last_price is not None and is_price_dropped(
        current_price, last_price, DROP_THRESHOLD
    ):
        message = (
            f"📉 <b>Gold Price Alert</b>\n\n"
            f"PURITY: {PURITY}\n"
            f"Previous: ₹{last_price}/g\n"
            f"Current: ₹{current_price}/g\n"
            f"Drop: ₹{round(last_price - current_price, 2)}"
        )
        send_telegram_notification(message)
    else:
        print("No significant drop")

    save_price(current_price)
    print("Price saved\n")

if __name__ == "__main__":
    run()