import aiohttp
import os

async def send_telegram_message(message):
    # Read from environment variables
    token = os.getenv("TELEGRAM_BOT_TOKEN")
    chat_id = os.getenv("TELEGRAM_CHAT_ID")

    if not token or not chat_id:
        print("❌ Telegram token or chat_id not set in environment variables")
        return

    url = f"https://api.telegram.org/bot{token}/sendMessage"

    async with aiohttp.ClientSession() as session:
        async with session.post(url, json={"chat_id": chat_id, "text": message}) as resp:
            if resp.status != 200:
                print(f"❌ Telegram error: {resp.status}")
            else:
                print(f"✅ Sent Telegram message: {message}")

