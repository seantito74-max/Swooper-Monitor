import asyncio
from core.main_loop import run_monitor

# Example configuration
config = {
    "scraper": {
        "poll_interval_seconds": 120  # change as needed
    }
}

# Run the monitor
asyncio.run(run_monitor(config))

