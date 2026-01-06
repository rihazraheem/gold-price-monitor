from dotenv import load_dotenv
import os

load_dotenv()
# Gold settings
PURITY = "24K"   # "24K" or "22K"
DROP_THRESHOLD = 50  #  per gram

# GoldAPI
GOLD_API_URL = "https://api.gold-api.com/price/XAU"
GOLD_API_KEY = os.getenv("GOLD_API_KEY")

# Telegram
TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")
