def apply_filters(listings, config, seen_store):
    """
    Filter listings by price, keywords, and if already seen.
    """
    results = []
    keywords = [k.lower() for k in config.get("keywords", [])]
    max_price = config.get("max_price", 999999)

    for item in listings:
        if seen_store.is_seen(item["id"]):
            continue
        if item["price"] > max_price:
            continue
        if not any(k in item["title"].lower() for k in keywords):
            continue
        seen_store.mark_seen(item["id"])
        results.append(item)
    return results

