class SeenMemory:
    """
    Simple in-memory storage for seen listings (for testing).
    Replace later with Redis in production.
    """
    def __init__(self):
        self._seen = set()

    def is_seen(self, listing_id: str) -> bool:
        return listing_id in self._seen

    def mark_seen(self, listing_id: str):
        self._seen.add(listing_id)

