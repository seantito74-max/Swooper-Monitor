import asyncio
from notify.telegram_notify import send_telegram_message
from playwright.async_api import async_playwright
from core.dedupe import SeenMemory
from core.filters import apply_filters

# -----------------------------
# Fetch real Facebook Marketplace listings
# -----------------------------
async def fetch_marketplace_listings(search_query="iPhone", location="perth", max_results=5):
    listings = []
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        page = await browser.new_page()

        url = f"https://www.facebook.com/marketplace/{location}/search?query={search_query}"
        await page.goto(url)

        await page.wait_for_selector("a[href*='/marketplace/item/']", timeout=10000)

        elements = await page.query_selector_all("a[href*='/marketplace/item/']")
        for el in elements[:max_results]:
            title = await el.inner_text()
            href = await el.get_attribute("href")
            price = 0  # Optional: scrape actual price if desired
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
async def run_monitor(poll_interval_seconds=60):
    seen = SeenMemory()
    count = 0

    while True:
        count += 1
        try:
            # Fetch new listings
            new_listings = await fetch_marketplace_listings(max_results=5)
            new_listings = apply_filters(new_listings, {}, seen)  # pass empty config if not needed

            for listing in new_listings:
                msg = f"📱 {listing['title']} - ${listing['price']}\n{listing['url']}"
                await send_telegram_message(msg)

            print(f"Cycle {count} complete. Waiting {poll_interval_seconds}s...")
        except Exception as e:
            print(f"❌ Error in cycle {count}: {e}")

        await asyncio.sleep(poll_interval_seconds)

# -----------------------------
# Start the monitor
# -----------------------------
if __name__ == "__main__":
    asyncio.run(run_monitor(poll_interval_seconds=60))  # change interval if you like

