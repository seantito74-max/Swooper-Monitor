import asyncio
from core.filters import apply_filters
from core.dedupe import SeenMemory
from notify.telegram_notify import send_telegram_message
from playwright.async_api import async_playwright

# -----------------------------
# Fetch real Facebook Marketplace listings
# -----------------------------
async def fetch_marketplace_listings(search_query, location, max_results=5):
    listings = []
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        page = await browser.new_page()
        
        url = f"https://www.facebook.com/marketplace/{location}/search?query={search_query}"
        await page.goto(url)
        
        # Wait for listings to load
        await page.wait_for_selector("a[href*='/marketplace/item/']", timeout=10000)
        
        # Extract listings
        elements = await page.query_selector_all("a[href*='/marketplace/item/']")
        for el in elements[:max_results]:
            title = await el.inner_text()
            href = await el.get_attribute("href")
            price = 0  # Optional: extract price with a selector if available
            listings.append({
                "id": href,
                "title": title,
                "price": price,
                "url": f"https://facebook.com{href}"
            })
        
        await browser.close()
    return listings

# -----------------------------
# Main monitor loop
# -----------------------------
async def run_monitor(config):
    seen = SeenMemory()
    count = 0

    while True:
        count += 1

        try:
            # Fetch new listings
            new_listings = await fetch_marketplace_listings("iPhone", "perth", max_results=5)
        except Exception as e:
            print(f"❌ Error fetching listings: {e}")
            await asyncio.sleep(config['scraper']['poll_interval_seconds'])
            continue

        # Filter out duplicates
        new_listings = apply_filters(new_listings, config, seen)

        # Send Telegram messages
        for listing in new_listings:
            msg = f"📱 {listing['title']} - ${listing['price']}\n{listing['url']}"
            try:
                await send_telegram_message(config['notify']['telegram'], msg)
            except Exception as e:
                print(f"❌ Error sending Telegram message: {e}")

        print(f"Cycle {count} complete. Waiting {config['scraper']['poll_interval_seconds']}s...")
        await asyncio.sleep(config['scraper']['poll_interval_seconds'])

