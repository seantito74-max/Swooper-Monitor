import asyncio
from core.main_loop import fetch_marketplace_listings
from notify.telegram_notify import send_telegram_message

# Telegram config
telegram_config = {
    "bot_token": "8334261640:AAFc9VywzdgaLFLhCQKxli6aZltlYjH8GIc",
    "chat_id": "5268751343"
}

async def test_run():
    # Fetch the latest 2 iPhone listings from Facebook Marketplace (Perth)
    listings = await fetch_marketplace_listings("iPhone", "perth", max_results=2)

    for listing in listings:
        msg = f"📱 {listing['title']} - ${listing['price']}\n{listing['url']}"
        await send_telegram_message(msg)


asyncio.run(test_run())

