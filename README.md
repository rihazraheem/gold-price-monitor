# Gold Price Monitor (XAU)

A Python-based gold price monitoring tool that tracks international XAU prices
and sends Telegram alerts when a significant price drop is detected.

## Features
- Monitors real-time XAU price (INR)
- Supports 24K calculation
- Telegram alerts on price drops
- Safe API key handling using environment variables

## Tech Stack
- Python
- GoldAPI
- Telegram Bot API

## Setup
```bash
git clone https://github.com/yourname/gold-price-monitor
cd gold-price-monitor
pip install -r requirements.txt



##Create .env:
GOLD_API_KEY=your_key
TELEGRAM_BOT_TOKEN=your_token
TELEGRAM_CHAT_ID=your_chat_id


##Run code
python main.py
